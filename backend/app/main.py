from fastapi import FastAPI
from app.database import engine
from sqlalchemy import text
from app.models.user import User
from app.models.task import Task
from app.database import Base
from app.routes.auth import router as auth_router
from app.routes.task import router as task_router

Base.metadata.create_all(bind=engine)

app=FastAPI()
app.include_router(auth_router)
app.include_router(task_router)

@app.get("/")
def root():
    return{
        "message":"DevTrack Backend Running Successfully"
    }

@app.get("/db-test")
def db_test():
    try:
        # Connecting to PostgreSQL
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return{
            "status":"success",
            "message":"Database Connected Successfully"
        }
    except Exception as e:
        return{
            "status":"error",
            "message":str(e)
        }