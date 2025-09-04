from app.db.session import async_session
from app.repositories.dataset_repository import DatasetRepository
from app.repositories.parameter_repository import ParameterRepository

async def get_dataset_repository() -> DatasetRepository:
    async with async_session() as session:
        return DatasetRepository(session)

async def get_parameter_repository() -> ParameterRepository:
    async with async_session() as session:
        return ParameterRepository(session)