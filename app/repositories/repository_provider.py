from app.repositories.dataset_repository import DatasetRepository
from app.db.session import async_session

async def get_dataset_repository() -> DatasetRepository:
    async with async_session() as session:
        return DatasetRepository(session)