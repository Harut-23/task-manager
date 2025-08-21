from uuid import UUID
from typing import List
from app.database import get_db
from sqlalchemy.orm import Session
from app.exceptions import TaskNotFoundError
from app.services.task_service import task_service
from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse

router = APIRouter(
    prefix="/tasks",
    tags=["tasks"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new task.
    """
    return task_service.create_task(db=db, task_in=task)

@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(
    task_id: UUID,
    db: Session = Depends(get_db)
):
    """
    Get task by ID.
    """
    try:
        return task_service.get_task(db=db, task_id=task_id)
    except TaskNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("/", response_model=List[TaskResponse])
async def get_tasks(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Get list of tasks.
    """
    return task_service.get_tasks(db=db, skip=skip, limit=limit)

@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: UUID,
    task: TaskUpdate,
    db: Session = Depends(get_db)
):
    """
    Update task by ID.
    """
    try:
        return task_service.update_task(db=db, task_id=task_id, task_in=task)
    except TaskNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: UUID,
    db: Session = Depends(get_db)
):
    """
    Delete task by ID.
    """
    try:
        task_service.delete_task(db=db, task_id=task_id)
    except TaskNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))

