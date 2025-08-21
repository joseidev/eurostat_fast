from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.dataset import DataSet

class DataSetRepository:
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def get_by_code(self, code: str) -> DataSet | None:
        result = await self.db.execute(select(DataSet).where(DataSet.code == code))
        return result.scalar_one_or_none()
    
    async def get_all(self) -> list[DataSet]:
        result = await self.db.execute(select(DataSet))
        return result.scalars().all()