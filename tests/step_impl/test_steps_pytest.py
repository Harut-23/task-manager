import pytest
from uuid import uuid4
from app.services.task_service import task_service
from app.schemas.task import TaskCreate, TaskUpdate
from app.exceptions import TaskNotFoundError
from app.models.task import TaskStatus

def test_create_task(db):
    """Test task creation."""
    task_data = TaskCreate(
        title="Test Task",
        description="Test Description",
        status=TaskStatus.CREATED
    )
    
    task = task_service.create_task(db=db, task_in=task_data)
    
    assert task.title == task_data.title
    assert task.description == task_data.description
    assert task.status == task_data.status
    assert task.id is not None

def test_get_task(db):
    """Test getting a task by ID."""
    # Create a task first
    task_data = TaskCreate(title="Test Task", description="Test Description")
    created_task = task_service.create_task(db=db, task_in=task_data)
    
    # Get the task
    retrieved_task = task_service.get_task(db=db, task_id=created_task.id)
    
    assert retrieved_task.id == created_task.id
    assert retrieved_task.title == created_task.title

def test_get_nonexistent_task(db):
    """Test getting a non-existent task."""
    fake_id = uuid4()
    
    with pytest.raises(TaskNotFoundError):
        task_service.get_task(db=db, task_id=fake_id)

def test_get_tasks_list(db):
    """Test getting list of tasks."""
    # Create multiple tasks
    for i in range(3):
        task_data = TaskCreate(title=f"Task {i}", description=f"Description {i}")
        task_service.create_task(db=db, task_in=task_data)
    
    tasks = task_service.get_tasks(db=db)
    
    assert len(tasks) == 3

def test_update_task(db):
    """Test updating a task."""
    # Create a task first
    task_data = TaskCreate(title="Original Title", description="Original Description")
    created_task = task_service.create_task(db=db, task_in=task_data)
    
    # Update the task
    update_data = TaskUpdate(title="Updated Title", status=TaskStatus.IN_PROGRESS)
    updated_task = task_service.update_task(
        db=db, task_id=created_task.id, task_in=update_data
    )
    
    assert updated_task.title == "Updated Title"
    assert updated_task.status == TaskStatus.IN_PROGRESS
    assert updated_task.description == "Original Description"  # Should remain unchanged

def test_delete_task(db):
    """Test deleting a task."""
    # Create a task first
    task_data = TaskCreate(title="Task to Delete", description="Will be deleted")
    created_task = task_service.create_task(db=db, task_in=task_data)
    
    # Delete the task
    result = task_service.delete_task(db=db, task_id=created_task.id)
    
    assert result is True
    
    # Verify task is deleted
    with pytest.raises(TaskNotFoundError):
        task_service.get_task(db=db, task_id=created_task.id)