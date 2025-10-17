from pydantic import BaseModel, Field

class FileMetadata(BaseModel):
    url: str = Field(..., description="S3 URL of the uploaded file")
    name: str = Field(..., description="Original file name")
    size: int = Field(..., description="File size in bytes")
    type: str = Field(..., description="File MIME type")
    task_id: str = Field(None, description="Associated task ID, if any")
