from sqlalchemy import (
    Column,Integer,String,DateTime,ForeignKey
)

from sqlalchemy.sql import func
from app.database import Base


class Task(Base):
    __tablename__="tasks"
    id=Column(
        Integer,
        primary_key=True,
        index=True
    )
    title=Column(
        String,
        nullable=False
    )
    description=Column(
        String,
        nullable=True
    )
    deadline=Column(
        DateTime,
        nullable=True
    )
    priority=Column(
        String,
        default="Medium"
    )
    status=Column(
        String,
        default="Pending"
    )
    category=Column(
        String,
        nullable=False
    )
    created_at=Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
    user_id=Column(
        Integer,
        ForeignKey("users.id")
    )