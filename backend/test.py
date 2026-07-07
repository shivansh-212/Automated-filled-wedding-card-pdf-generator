from fastapi import FastAPI, status, HTTPException, Depends,Response
from pydantic import BaseModel, Field,field_validator 
from sqlalchemy.orm import Session

from db import sessionlocal , engine
from db_model import  bus_details

import db_model

db_model.base.metadata.create_all(bind=engine)

app = FastAPI()
class b_detail(BaseModel):
 
    bussiness_name: str = Field(..., description="Business Name")
    bussiness_rating: float = Field(..., description="Business Rating", ge=0, le=5)

def get_db():
    db = sessionlocal()

    try:
        yield db
    finally:
        db.close()


   

@app.post("/bussiness_details", status_code=status.HTTP_201_CREATED)
async def add_bus_details(bus: b_detail,db:Session=Depends(get_db),status_code=status.HTTP_201_CREATED):
   
    new_bus =  bus_details(**bus.dict())
        
        
    db.add(new_bus)
    db.commit()
    db.refresh(new_bus)
    db.close()
    return {"message": "Business details added successfully", "bussiness_id": new_bus.bussiness_id}


@app.get("/bussiness_details", status_code=status.HTTP_200_OK)
async def get_bus_details(db: Session = Depends(get_db)):
    bus_details_list = db.query(bus_details).all()
    return bus_details_list    


@app.put("/bussiness_details/{id}",status_code= status.HTTP_100_CONTINUE)
async def update_bus_details(id:int,bus:b_detail,db:Session=Depends(get_db)):
    bus_detail = db.query(bus_details).filter(bus_details.bussiness_id == id).first()
    if not bus_detail:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Business details not found")
    
    bus_detail.bussiness_name = bus.bussiness_name
    bus_detail.bussiness_rating = bus.bussiness_rating
    
    db.commit()
    db.refresh(bus_detail)
    return {"message": "Business details updated successfully", "bussiness_id": bus_detail.bussiness_id}