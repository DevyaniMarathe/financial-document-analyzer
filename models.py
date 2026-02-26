from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from database import Base

class AnalysisResult(Base):
    __tablename__ = "analysis_results"

    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(String, index=True)
    file_name = Column(String)
    query = Column(String)
    result = Column(Text)
    status = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())