from motor.motor_asyncio import AsyncIOMotorClient
from fastapi import HTTPException, status
from .config import MONGO_URL, DB_NAME

client = AsyncIOMotorClient(MONGO_URL)
db = client[DB_NAME]

async def get_db():
    try:
        await client.admin.command("ping")
        return db
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database connection failed: {str(e)}"
        )
