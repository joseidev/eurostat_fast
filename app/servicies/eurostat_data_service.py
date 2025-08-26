from app.clients.eurostat import EurostatClient
from app.models.dataset import Dataset
from app.repositories.dataset_repository import DatasetRepository
from typing import Optional

class EurostatDataService:
    def __init__(
        self,
        eurostat_client: EurostatClient,
        dataset_repository: DatasetRepository
    ):
        self.eurostat_client = eurostat_client
        self.dataset_repository = dataset_repository
    
    async def get_data(self, dataset_code: str, query_params: Optional[dict]):
        try: 
            dataset: Dataset = await self.dataset_repository.get_by_code(dataset_code)
        except:
            return []
        params = dataset.fixed_params
        if query_params:
            params |= query_params
        return self.eurostat_client.get_data(dataset_code, filter_params=params)        
        