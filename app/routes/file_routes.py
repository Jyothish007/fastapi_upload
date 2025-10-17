from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
from io import BytesIO
import uuid
from ..database import get_db
from ..models.file_models import FileMetadata
from ..utils.s3_utils import upload_to_s3

router = APIRouter(prefix="/files", tags=["Files"])

@router.post("/upload", response_model=FileMetadata)
async def upload_file(file: UploadFile = File(...), task_id: str = Form(None), db=Depends(get_db)):
    try:
        contents = await file.read()
        file_stream = BytesIO(contents)
        file_extension = file.filename.split(".")[-1]
        unique_filename = f"{uuid.uuid4()}.{file_extension}"

        file_url = await upload_to_s3(file_stream, unique_filename, file.content_type)

        metadata = {
            "url": file_url,
            "name": file.filename,
            "size": len(contents),
            "type": file.content_type,
            "task_id": task_id
        }

        result = await db.files.insert_one(metadata)
        inserted_metadata = await db.files.find_one({"_id": result.inserted_id})

        return FileMetadata(**inserted_metadata)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
