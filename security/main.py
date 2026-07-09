from fastapi import FastAPI,Depends,HTTPException,status
from db import engine,session
from models import user
from schema import userdata
from auth import hash_password
import models





models.base.metadata.create_all(bind=engine)

app = FastAPI()

def database():
    db = session()
    try:
        yield db
    finally:
        db.close()
      


@app.post("/register",status_code=201)
async def register_user(user_data:userdata , status=status.HTTP_201_CREATED,db:session = Depends(database)):
    hashed = hash_password(user_data.Password)
    user_data.Password = hashed

    new_user = user(**user_data.dict())
    



    exist = db.query(user).filter(user.username == new_user.username).first()

    if exist is not None:
        raise HTTPException(status_code=400, detail="Username already exists")

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "User registered successfully", "username": new_user.username}
    raise HTTPException(status_code=400, detail="Username already exists")


@app.get('/register/{username}')
async def get_user(username: str, db: session = Depends(database)):
    user_data = db.query(user).filter(user.username == username).first()
    if not user_data:
        raise HTTPException(status_code=404, detail="User not found")
    return user_data