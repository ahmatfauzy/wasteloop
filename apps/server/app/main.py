import logging
from typing import Annotated

from fastapi import Depends, FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.config import get_settings
from app.database import database_is_ready, get_db
from app.schemas import UploadResponse
from app.storage import delete_file, upload_file
from wasteloop_db import UploadedAsset

settings = get_settings()
logger = logging.getLogger(__name__)
app = FastAPI(title="Wasteloop API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health() -> dict[str, str]:
    try:
        database_is_ready()
    except SQLAlchemyError as exc:
        raise HTTPException(status_code=503, detail="Database unavailable") from exc
    return {"status": "ok", "database": "connected"}


@app.post("/api/uploads")
def create_upload(
    db: Annotated[Session, Depends(get_db)],
    file: UploadFile = File(...),
) -> UploadResponse:
    cloudinary_result = None
    try:
        cloudinary_result = upload_file(file.file)
        asset = UploadedAsset(
            public_id=cloudinary_result["public_id"],
            secure_url=cloudinary_result["secure_url"],
            resource_type=cloudinary_result["resource_type"],
            original_name=file.filename,
            mime_type=file.content_type,
            bytes=cloudinary_result.get("bytes"),
        )
        db.add(asset)
        db.commit()
        return asset
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except SQLAlchemyError as exc:
        db.rollback()
        if cloudinary_result is not None:
            try:
                delete_file(cloudinary_result["public_id"], cloudinary_result["resource_type"])
            except Exception:
                logger.exception("Could not remove Cloudinary asset after database failure")
        raise HTTPException(status_code=503, detail="Uploaded file metadata could not be saved") from exc
    except Exception as exc:
        raise HTTPException(status_code=502, detail="Cloudinary upload failed") from exc
    finally:
        file.file.close()
