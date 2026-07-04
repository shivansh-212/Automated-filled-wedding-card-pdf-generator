from fastapi import FastAPI, status, HTTPException, Depends,Response
from pydantic import BaseModel, Field,field_validator
import time
from db import sessionlocal , engine
from db_model import  bus_details

import db_model

db_model.base.metadata.create_all(bind=engine)

app = FastAPI()






   

@app.post("/bussiness_details", status_code=status.HTTP_201_CREATED)
async def add_bus_details(bus: bus_details):
    db = sessionlocal()
    new_bus =  bus_details(
        bussiness_id=bus.bussiness_id,
        bussiness_name=bus.bussiness_name,
        bussiness_rating=bus.bussiness_rating
    )
    db.add(new_bus)
    db.commit()
    db.refresh(new_bus)
    db.close()
    return {"message": "Business details added successfully", "bussiness_id": new_bus.bussiness_id}

                  