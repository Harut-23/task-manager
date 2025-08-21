from uuid import UUID
from typing import List
from sqlalchemy.orm import Session
from app.crud.task_crud import task_crud
from app.exceptions import TaskNotFoundError
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse

class TaskService:
    def create_task(self, db: Session, task_in: TaskCreate) -> TaskResponse:
        task = task_crud.create(db, task_in)
        return TaskResponse.from_orm(task)
    
    def get_task(self, db: Session, task_id: UUID) -> TaskResponse:
        task = task_crud.get(db, task_id)
        if not task:
            raise TaskNotFoundError(f"Task with id {task_id} not found")
        return TaskResponse.from_orm(task)
    
    def get_tasks(self, db: Session, skip: int = 0, limit: int = 100) -> List[TaskResponse]:
        tasks = task_crud.get_list(db, skip, limit)
        return [TaskResponse.from_orm(task) for task in tasks]
    
    def update_task(self, db: Session, task_id: UUID, task_in: TaskUpdate) -> TaskResponse:
        task = task_crud.update(db, task_id, task_in)
        if not task:
            raise TaskNotFoundError(f"Task with id {task_id} not found")
        return TaskResponse.from_orm(task)
    
    def delete_task(self, db: Session, task_id: UUID) -> bool:
        success = task_crud.delete(db, task_id)
        if not success:
            raise TaskNotFoundError(f"Task with id {task_id} not found")
        return True

task_service = TaskService()