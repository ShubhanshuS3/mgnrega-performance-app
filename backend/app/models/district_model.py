from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class DistrictPerformance(Base):
    __tablename__ = "district_performance"

    id = Column(Integer, primary_key=True, index=True)
    district_name = Column(String, index=True)
    month = Column(String)
    total_persondays = Column(Float)
    households_worked = Column(Integer)
    expenditure = Column(Float)
    last_updated = Column(DateTime, default=datetime.utcnow)
