from typing import Optional
from pydantic import BaseModel


class FileUploadResponse(BaseModel):
    url: str
    filename: str
    size: int
    content_type: str
