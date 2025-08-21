from uuid import UUID
from app.models.task import Task
from typing import List, Optional
from sqlalchemy.orm import Session
from app.schemas.task import TaskCreate, TaskUpdate

class TaskCRUD:
    def create(self, db: Session, task_in: TaskCreate) -> Task:
        task = Task(**task_in.model_dump())
        db.add(task)
        db.commit()
        db.refresh(task)
        return task
    
    def get(self, db: Session, task_id: UUID) -> Optional[Task]:
        return db.query(Task).filter(Task.id == task_id).first()
    
    def get_list(self, db: Session, skip: int = 0, limit: int = 100) -> List[Task]:
        return db.query(Task).offset(skip).limit(limit).all()
    
    def update(self, db: Session, task_id: UUID, task_in: TaskUpdate) -> Optional[Task]:
        task = self.get(db, task_id)
        if not task:
            return None
        
        update_data = task_in.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(task, field, value)
        
        db.commit()
        db.refresh(task)
        return task
    
    def delete(self, db: Session, task_id: UUID) -> bool:
        task = self.get(db, task_id)
        if not task:
            return False
        
        db.delete(task)
        db.commit()
        return True

task_crud = TaskCRUD()