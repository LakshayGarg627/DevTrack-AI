# sqlalchemy talks to PostgresSQL
# quote_plus() safely handles special characters in password

from sqlalchemy import create_engine,text
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
from urllib.parse import quote_plus

import os

load_dotenv()

# Gettings values from .env
DB_USER=os.getenv("DB_USER")
DB_PASSWORD=os.getenv("DB_PASSWORD")
DB_HOST=os.getenv("DB_HOST")
DB_PORT=os.getenv("DB_PORT")
DB_NAME=os.getenv("DB_NAME")


# Creating the database Url
DATABASE_URL=(
    f"postgresql://{DB_USER}:{quote_plus(DB_PASSWORD)}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# Creating Engine - A bridge between FastAPI and PostgreSQL
engine=create_engine(DATABASE_URL)

# Creating Session Factory
SessionLocal=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base is used to create database table models in SQLAlchemy
Base=declarative_base()


# One resuable helper function jo har api ko database connection dega and kaam khatam hone par connection close kr dega
def get_db():
    db=SessionLocal()

    try:
        yield db
    finally:
        db.close()
