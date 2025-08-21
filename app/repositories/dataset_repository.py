from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.dataset import Dataset

class DatasetRepository:
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def get_by_code(self, code: str) -> Dataset | None:
        result = await self.db.execute(select(Dataset).where(Dataset.code == code))
        return result.scalar_one_or_none()
    
    async def get_all(self) -> list[Dataset]:
        result = await self.db.execute(select(Dataset))
        return result.scalars().all()