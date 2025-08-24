from app.servicies.eurostat_data_service import EurostatDataService
from app.clients.eurostat import EurostatClient
from app.repositories.repository_provider import get_dataset_repository

async def get_eurostat_data_service() -> EurostatDataService:
    eurostat_client = EurostatClient()
    dataset_repository = await get_dataset_repository()
    return EurostatDataService(eurostat_client, dataset_repository)