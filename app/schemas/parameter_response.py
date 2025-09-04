from typing import List
from pydantic import BaseModel

class ParameterValueResponse(BaseModel):
    code: str
    description: str

    class Config:
        orm_mode = True  # allows conversion from SQLAlchemy objects

class ParameterResponse(BaseModel):
    code: str
    name: str
    description: str
    parameter_values: List[ParameterValueResponse] = []

    class Config:
        orm_mode = True
