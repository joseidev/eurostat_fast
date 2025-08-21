from app.repositories.dataset_repository import DataSetRepository
from app.db.session import async_session

async def get_dataset_repository() -> DataSetRepository:
    async with async_session() as session:
        yield DataSetRepository(session)