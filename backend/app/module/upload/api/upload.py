import os
import uuid
import shutil
from typing import List
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import StreamingResponse

from app.core.response import ApiResponse
from app.module.upload.schema.upload import FileUploadResponse

router = APIRouter(prefix="/upload", tags=["文件上传"])

UPLOAD_DIR = "uploads"
ALLOWED_IMAGE_TYPES = {"image/jpeg", "image/png", "image/gif", "image/webp", "image/jpg"}
MAX_FILE_SIZE = 10 * 1024 * 1024
MAX_FILES = 10


def ensure_upload_dir():
    os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/image", response_model=ApiResponse[FileUploadResponse])
async def upload_image(file: UploadFile = File(...)):
    ensure_upload_dir()
    content_type = file.content_type or ""
    if content_type not in ALLOWED_IMAGE_TYPES:
        raise HTTPException(status_code=400, detail="不支持的文件类型")
    file_content = await file.read()
    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=400, detail="文件大小超过 10MB")
    ext = os.path.splitext(file.filename or "file.png")[1].lower()
    if not ext:
        ext = ".png"
    filename = f"{uuid.uuid4().hex}{ext}"
    filepath = os.path.join(UPLOAD_DIR, filename)
    with open(filepath, "wb") as f:
        f.write(file_content)
    return ApiResponse(
        data=FileUploadResponse(
            url=f"/uploads/{filename}",
            filename=filename,
            size=len(file_content),
            content_type=content_type,
        )
    )


@router.post("/images", response_model=ApiResponse[List[FileUploadResponse]])
async def upload_images(files: List[UploadFile] = File(...)):
    ensure_upload_dir()
    if len(files) > MAX_FILES:
        raise HTTPException(status_code=400, detail=f"最多上传 {MAX_FILES} 个文件")
    results = []
    for file in files:
        content_type = file.content_type or ""
        if content_type not in ALLOWED_IMAGE_TYPES:
            raise HTTPException(status_code=400, detail=f"不支持的文件类型: {file.filename}")
        file_content = await file.read()
        if len(file_content) > MAX_FILE_SIZE:
            raise HTTPException(status_code=400, detail=f"文件大小超过 10MB: {file.filename}")
        ext = os.path.splitext(file.filename or "file.png")[1].lower()
        if not ext:
            ext = ".png"
        filename = f"{uuid.uuid4().hex}{ext}"
        filepath = os.path.join(UPLOAD_DIR, filename)
        with open(filepath, "wb") as f:
            f.write(file_content)
        results.append(FileUploadResponse(
            url=f"/uploads/{filename}",
            filename=filename,
            size=len(file_content),
            content_type=content_type,
        ))
    return ApiResponse(data=results)
