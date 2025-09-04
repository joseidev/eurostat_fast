from sqlalchemy.orm import joinedload
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.dataset_parameter import DatasetParameter

class ParameterRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_parameters_with_values(self):
        result = await self.db.execute(
            select(DatasetParameter).options(joinedload(DatasetParameter.parameter_values))
        )
        return result.scalars().unique().all()
