import boto3
import asyncio
from functools import partial
from io import BytesIO
from ..config import AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, AWS_REGION, AWS_BUCKET_NAME

s3_client = boto3.client(
    's3',
    aws_access_key_id=AWS_ACCESS_KEY_ID,
    aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
    region_name=AWS_REGION
)

async def upload_to_s3(file_stream: BytesIO, filename: str, content_type: str) -> str:
    loop = asyncio.get_event_loop()
    func = partial(
        s3_client.upload_fileobj,
        file_stream,
        AWS_BUCKET_NAME,
        filename,
        ExtraArgs={"ContentType": content_type}
    )
    await loop.run_in_executor(None, func)
    return f"https://{AWS_BUCKET_NAME}.s3.{AWS_REGION}.amazonaws.com/{filename}"
