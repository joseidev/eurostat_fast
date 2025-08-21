from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any

class DataSetResponse(BaseModel):
    id: int
    code: str
    eurostat_last_update: datetime
    description: str
    data_start: int
    data_end: int
    fix_params: Optional[Dict[str, Any]] = None
    query_params: Optional[Dict[str, Any]] = None
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True  # This allows Pydantic to read from SQLAlchemy models