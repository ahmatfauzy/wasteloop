from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.exc import SQLAlchemyError

from app.config import get_settings
from app.database import database_is_ready
from app.storage import upload_file

settings = get_settings()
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
def create_upload(file: UploadFile = File(...)) -> dict[str, str]:
    try:
        result = upload_file(file.file)
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=502, detail="Cloudinary upload failed") from exc
    finally:
        file.file.close()

    return {
        "public_id": result["public_id"],
        "secure_url": result["secure_url"],
        "resource_type": result["resource_type"],
    }
