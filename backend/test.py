from fastapi import FastAPI, status, HTTPException, Depends
from pydantic import BaseModel
import time
from db import sessionlocal , engine
from db_model import babhani_hethar

import db_model

db_model.base.metadata.create_all(bind=engine)

app = FastAPI()

babhani_hetha = [
    { "name": "Alice", "age": 25, "present": True},
    { "name": "Bob", "age": 30, "present": False},
    { "name": "Charlie", "age": 35, "present": True},



]
def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()
    
  
   
   

@app.get("/babhani_hethar", status_code=status.HTTP_200_OK)
async def get_babhani_hethar():
    db = sessionlocal()
    babhani_hethar_list = db.query(babhani_hethar).all()
    db.close()
    return babhani_hethar_list


@app.delete("/babhani_hethar/{id}", status_code=status.HTTP_200_OK)
async def get_babhani_hethar(id:int):
    db = sessionlocal()
    item = db.query(babhani_hethar).filter(babhani_hethar.id==id).first()
    if not item:
        db.close()
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Item with id {id} not found")

    db.delete(item)
    db.commit()
    db.close()


@app.put("/babhani_hethar/{id}", status_code=status.HTTP_200_OK)
async def update_data(id:int, name:str, age:int, present:bool):
    db = sessionlocal()
    item = db.query(babhani_hethar).filter(babhani_hethar.id==id).first()
    if not item:
        db.close()
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Item with id {id} not found")
    
    item.name = name
    item.age = age
    item.present = present
    db.commit()
    db.close()

                  