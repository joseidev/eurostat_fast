from sqlalchemy.orm import joinedload
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.dataset_parameter import DatasetParameter

class ParameterRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_parameters_with_values(self):
        result = await self.db.execute(
            select(DatasetParameter)
            .options(joinedload(DatasetParameter.parameter_values))
        )
        return result.scalars().unique().all()

    async def get_parameter_by_code(self, parameter_code: str):
        result = await self.db.execute(
            select(DatasetParameter)
            .options(joinedload(DatasetParameter.parameter_values))
            .where(DatasetParameter.code == parameter_code)
        )
        return result.scalars().unique().first()