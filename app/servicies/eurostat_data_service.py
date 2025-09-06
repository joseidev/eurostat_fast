from app.clients.eurostat import EurostatClient
from app.models.dataset import Dataset
from app.repositories.dataset_repository import DatasetRepository
from typing import Optional, List, Dict, Any

class EurostatDataService:
    def __init__(
        self,
        eurostat_client: EurostatClient,
        dataset_repository: DatasetRepository
    ):
        self.eurostat_client = eurostat_client
        self.dataset_repository = dataset_repository

    def _clean_header(self, header: str) -> str:
        """Clean Eurostat column headers"""
        # Handle geo\\TIME_PERIOD pattern
        if header.startswith("geo\\"):
            return "geo"
    
        return header

    def _transform_to_dicts(self, raw_data: List[List[Any]]) -> List[Dict[str, Any]]:
        """Transform Eurostat array format to list of dictionaries"""
        if not raw_data or len(raw_data) < 2:
            return []
        
        # First array contains the column headers
        headers = raw_data[0]

        # Clean up headers
        headers = [self._clean_header(header) for header in headers]
        
        # Subsequent arrays contain the data rows
        data_rows = raw_data[1:]
        
        # Convert each data row to a dictionary
        result = []
        for row in data_rows:
            if len(row) == len(headers):
                row_dict = {}
                for i, header in enumerate(headers):
                    row_dict[header] = row[i]
                result.append(row_dict)
        
        return result
    
    async def get_data(self, dataset_code: str, query_params: Optional[dict]):
        try: 
            dataset: Dataset = await self.dataset_repository.get_by_code(dataset_code)
        except:
            return []
        params = dataset.fixed_params
        if query_params:
            params |= query_params
        raw_data = self.eurostat_client.get_data(dataset_code, filter_params=params)
        return self._transform_to_dicts(raw_data)
        