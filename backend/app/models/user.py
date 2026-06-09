from sqlalchemy import Column, Integer, String
from app.database import Base

# This file models/user.py tells the PostGreSQL how sould the table look
class User(Base):
    __tablename__="users"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String,nullable=False)
    email=Column(String,unique=True,nullable=False)
    password=Column(String,nullable=False)
    