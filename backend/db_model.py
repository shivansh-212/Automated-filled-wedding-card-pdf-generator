from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Boolean,Float,CheckConstraint
base = declarative_base()


class bus_details(base):
    __tablename__ = "bus_details"

    bussiness_id  = Column(Integer, primary_key=True, index=True)
    bussiness_name = Column(String, nullable=False)
    bussiness_rating = Column(Float,CheckConstraint('bussiness_rating>=1 AND bussiness_rating<=5'), nullable=False)