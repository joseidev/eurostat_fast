from sqlalchemy import Column, Integer, String, DateTime, JSON
from app.db.base import Base

class DataSet(Base):
    __tablename__ = "datasets"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String, unique=True, nullable=False)
    last_update = Column(DateTime, nullable=False)
    description = Column(String, nullable=False)
    data_start = Column(Integer, nullable=False )
    data_end = Column(Integer, nullable=False )
    fix_params = Column(JSON)
    query_params = Column(JSON)