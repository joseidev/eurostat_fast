from sqlalchemy import Column, Integer, String, DateTime, JSON, Text
from sqlalchemy.sql import func
from app.db.base import Base

class Dataset(Base):
    __tablename__ = "datasets"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String, unique=True, nullable=False)
    eurostat_last_update = Column(DateTime(timezone=True), nullable=False)
    name = Column(Text, nullable=False)
    data_start = Column(String, nullable=False )
    data_end = Column(String, nullable=False )
    fixed_params = Column(JSON, nullable=True)
    query_params = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())