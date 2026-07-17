from fastapi import FastAPI,Depends,HTTPException,status
from db import engine,session
from models import user
from schema import userdata,login
from auth import hash_password,Verify_password,create_access_token,get_current_user
from sqlalchemy.orm import Session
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
async def register_user(user_data:userdata , status=status.HTTP_201_CREATED,db:Session = Depends(database)):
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


@app.get('/register',status_code=200)
async def get_user( db: Session = Depends(database)):
    user_data = db.query(user).all()
   
    return user_data

@app.post("/register/login",status_code=200)
async def login_user(user_login:login,db:Session = Depends(database)):
    user_data = db.query(user).filter(user_login.username == user.username).first()
    if not user_data:
        raise HTTPException(status_code=404, detail="Invalid password or Username")
    
    
    if Verify_password(user_login.Password,user_data.Password) == False:
        raise HTTPException(status_code=401, detail="Invalid password or Username")
    
    access_token = create_access_token ({"sub":user_login.username})

    return {"message": "Login successful", 
            "access_token" : access_token,
            "token_type"        : "bearer" 
              }

@app.get("/register/token",status_code=200)
async def current_user(user:str = Depends(get_current_user),db:Session = Depends(database)):
    user_data = db.query(user).filter(user.username == user).first()

    if user_data is None:
        raise HTTPException(status_code=404, detail="User is unauthorized")
    
    return {"message": "User is authorized", "username": user_data.username}

   