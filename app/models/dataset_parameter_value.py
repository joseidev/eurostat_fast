from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base

class DatasetParameterValue(Base):
    __tablename__ = "dataset_parameter_values"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String, unique=True, nullable=False)
    description = Column(Text, nullable=False)
    parameter_code = Column(String, ForeignKey("dataset_parameters.code"), nullable=False)
    is_in_use = Column(Boolean, nullable=False)
    parameter = relationship("DatasetParameter", back_populates="parameter_values")