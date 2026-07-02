from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Boolean
base = declarative_base()


class babhani_hethar(base):
    __tablename__ = "babhani_hethar"

    id = Column(Integer,primary_key = True , autoincrement = True,index=True,)
    name =  Column(String(50),nullable=False) 
    age =   Column(Integer,nullable=False)
    present = Column(Boolean, default=False) 