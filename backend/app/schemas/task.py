from pydantic import BaseModel
from datetime import datetime
from typing import Optional


# Inheriting BaseModel means this class is a pydantic schema
class TaskCreate(BaseModel):
    title:str
    description:Optional[str]=None
    deadline:Optional[datetime]=None
    priority:str="Medium"
    category:str

class TaskUpdate(BaseModel):
    title:Optional[str]=None
    description:Optional[str]=None
    deadline:Optional[datetime]=None
    priority:Optional[str]=None
    status:Optional[str]=None
    category:Optional[str]=None

class TaskResponse(BaseModel):
    id:int
    title:str
    description:Optional[str]
    deadline:Optional[datetime]
    priority:str
    status:str
    category:str
    user_id:int
    created_at:datetime

    class Config:
        from_attributes:True

class TaskStats(BaseModel):
    total_tasks:int
    completed_tasks:int
    pending_tasks:int
    in_progress_tasks:int