from sqlalchemy.orm import sessionmaker 
from sqlalchemy import create_engine
db_url = "postgresql://postgres:2102@localhost:5432/userbase"
engine = create_engine(db_url)

sessionlocal = sessionmaker(autoflush=False,autocommit =False,bind=engine)

