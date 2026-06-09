from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from app.database import get_db

from app.models.task import Task
from app.models.user import User

from app.schemas.task import (
    TaskCreate,
    TaskResponse,
    TaskUpdate,
    TaskStats
)

from typing import List
from app.routes.auth import get_current_user

router=APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

@router.post("/",response_model=TaskResponse)
def create_task(
    task:TaskCreate,
    db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user)
):
    new_task=Task(
        title=task.title,
        description=task.description,
        deadline=task.deadline,
        priority=task.priority,
        category=task.category,
        user_id=current_user.id
    )
    
    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task

@router.get("/",response_model=List[TaskResponse])
def get_tasks(
    category:str=None,
    status:str=None,
    priority:str=None,
    db: Session=Depends(get_db),
    current_user:User=Depends(get_current_user)
): 
    query=(
        db.query(Task).filter(Task.user_id==current_user.id)
    )
    if category:
        query=query.filter(
            Task.category==category
        )
    if status:
        query=query.filter(
            Task.status==status
        )
    if priority:
        query=query.filter(
            Task.priority==priority
        )
    tasks=query.all()
    return tasks

@router.get(
        "/stats",
        response_model=TaskStats
)
def get_tasks_stats(
    db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user)
):
    total_tasks=(
        db.query(Task).filter(
            Task.user_id==current_user.id
        ).count()
    )
    completed_tasks=(
        db.query(Task)
        .filter(
            Task.user_id==current_user.id,
            Task.status=="Completed"
        ).count()
    )
    pending_tasks=(
        db.query(Task)
        .filter(
            Task.user_id==current_user.id,
            Task.status=="Pending"
        )
        .count()
    )

    in_progress_tasks=(
        db.query(Task)
        .filter(
            Task.user_id==current_user.id,
            Task.status=="In Progress"
        ).count()
    )

    return {
        "total_tasks":total_tasks,
        "completed_tasks":completed_tasks,
        "pending_tasks":pending_tasks,
        "in_progress_tasks":in_progress_tasks
    }
    


@router.get(
    "/{task_id}",
    response_model=TaskResponse
)
def get_task(
    task_id:int,
    db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user)
):
    task=(
        db.query(Task).filter(
            Task.id==task_id,
            Task.user_id==current_user.id
        ).first()
    )
    if(not task):
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )
    return task
    
@router.put(
    "/{task_id}",
    response_model=TaskResponse
)
def update_task(
    task_id:int,
    task_data:TaskUpdate,
    db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user)
):
    task=(db.query(Task)
    .filter(
        Task.id==task_id,
        Task.user_id==current_user.id
    ).first()
    )
    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )
    
    update_data=task_data.model_dump(
        exclude_unset=True
    )
    for key,value in update_data.items():
        setattr(task,key,value)
    db.commit()
    db.refresh(task)
    return task



@router.delete("/{task_id}")
def delete_task(
    task_id:int,
    db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user)
):
    task=(
        db.query(Task).filter(
            Task.id==task_id,
            Task.user_id==current_user.id
        ).first()
    )
    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )
    db.delete(task)
    db.commit()

    return{
        "message":"Task deleted successfully"
    }

