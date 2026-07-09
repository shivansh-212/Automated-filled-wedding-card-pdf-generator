from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Boolean,Float,CheckConstraint,text
base = declarative_base()

class user(base):
    __tablename__ = "userdata"

    username = Column(String(50), primary_key=True, index=True)
    name = Column(String(50), nullable=True)
    Password = Column(String(500), nullable=False)


      

       