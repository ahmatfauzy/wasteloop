from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class UploadResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    public_id: str
    secure_url: str
    resource_type: str
    original_name: str | None
    mime_type: str | None
    bytes: int | None
    created_at: datetime
