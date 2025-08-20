from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import async_session
from app.clients.eurostat import EurostatClient

router = APIRouter(prefix="/v1")
client = EurostatClient()

async def get_db():
    async with async_session() as session:
        yield session

@router.get("/data/{dataset_code}")
def get_code_toc(dataset_code: str):
    try:
        return client.get_toc(dataset_code)
    except ValueError as e:
        raise HTTPException(status_code=404, detail={"message": str(e), "application_error_code": 800})