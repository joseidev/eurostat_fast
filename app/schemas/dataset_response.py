from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any

class DatasetResponse(BaseModel):
    id: int
    code: str
    eurostat_last_update: datetime
    description: str
    data_start: str
    data_end: str
    fixed_params: Optional[Dict[str, Any]] = None
    query_params: Optional[Dict[str, Any]] = None
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True  # This allows Pydantic to read from SQLAlchemy models