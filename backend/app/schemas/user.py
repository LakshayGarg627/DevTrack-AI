from pydantic import BaseModel, EmailStr

# This file tells FASTAPI what data can come in and what data can go out?


# This schema is used when POST /register
class UserCreate(BaseModel):
     name:str
     email:EmailStr
     password:str
    
# This schema is used for outgoing data or when data is requested
class UserResponse(BaseModel):
     id:int
     name:str
     email:str


     class Config:
          from_attributes=True

class UserLogin(BaseModel):
     email:EmailStr
     password:str
