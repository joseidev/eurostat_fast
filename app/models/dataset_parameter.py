from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base

class DatasetParameter(Base):
    __tablename__ = "dataset_parameters"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String, unique=True, nullable=False)
    name = Column(Text, unique=True, nullable=False)
    description = Column(Text, nullable=False)
    parameter_values = relationship("DatasetParameterValue", back_populates="parameter")