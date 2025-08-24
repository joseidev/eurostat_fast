import eurostat
from typing import Optional

class EurostatClient:

    def get_toc(self, code: str) -> dict:
        data = eurostat.get_toc(dataset=code)
        if isinstance(data, list) and len(data) >= 2:
            keys = data[0]
            values = data[1]
            return dict(zip(keys, values))
        else:
            raise ValueError("Data not available")

    def get_data(self, dataset_code: str, filter_params: Optional[dict]) -> dict:
        return eurostat.get_data(dataset_code, filter_pars=filter_params)