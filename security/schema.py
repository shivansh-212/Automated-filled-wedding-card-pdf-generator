from pydantic import BaseModel, Field, field_validator

class userdata(BaseModel):
    username : str
    name : str 
    Password:str

class login(BaseModel):
    username : str
    Password:str    
    
