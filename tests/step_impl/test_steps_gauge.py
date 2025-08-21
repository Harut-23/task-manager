from app.main import app
from fastapi.testclient import TestClient
from app.database import get_db, Base, engine
from getgauge.python import step, before_scenario, after_scenario

client = TestClient(app)

# Test data storage
class TestContext:
    def __init__(self):
        self.task_id = None
        self.response = None
        self.tasks = []

context = TestContext()

@before_scenario
def setup_scenario():
    """Setup before each scenario."""
    Base.metadata.create_all(bind=engine)
    context.task_id = None
    context.response = None
    context.tasks = []

@after_scenario
def cleanup_scenario():
    """Cleanup after each scenario."""
    Base.metadata.drop_all(bind=engine)

@step("I create a task with title <title> and description <description>")
def create_task(title, description):
    """Create a new task."""
    task_data = {
        "title": title,
        "description": description,
        "status": "создано"
    }
    
    context.response = client.post("/api/v1/tasks/", json=task_data)
    
    if context.response.status_code == 201:
        task = context.response.json()
        context.task_id = task["id"]

@step("The task should be created successfully")
def verify_task_created():
    """Verify task was created successfully."""
    assert context.response.status_code == 201
    task = context.response.json()
    assert "id" in task
    assert task["status"] == "создано"

@step("I get the task by ID")
def get_task_by_id():
    """Get task by ID."""
    assert context.task_id is not None
    context.response = client.get(f"/api/v1/tasks/{context.task_id}")

@step("I should receive the task details")
def verify_task_details():
    """Verify task details are returned."""
    assert context.response.status_code == 200
    task = context.response.json()
    assert task["id"] == context.task_id

@step("I get all tasks")
def get_all_tasks():
    """Get all tasks."""
    context.response = client.get("/api/v1/tasks/")

@step("I should receive a list of tasks")
def verify_tasks_list():
    """Verify tasks list is returned."""
    assert context.response.status_code == 200
    tasks = context.response.json()
    assert isinstance(tasks, list)
    context.tasks = tasks

@step("The list should contain <count> task")
def verify_tasks_count(count):
    """Verify tasks count."""
    expected_count = int(count)
    assert len(context.tasks) == expected_count

@step("I update the task title to <new_title>")
def update_task_title(new_title):
    """Update task title."""
    assert context.task_id is not None
    update_data = {"title": new_title}
    context.response = client.put(f"/api/v1/tasks/{context.task_id}", json=update_data)

@step("The task should be updated successfully")
def verify_task_updated():
    """Verify task was updated successfully."""
    assert context.response.status_code == 200
    task = context.response.json()
    assert task["id"] == context.task_id

@step("The task title should be <expected_title>")
def verify_task_title(expected_title):
    """Verify task title."""
    task = context.response.json()
    assert task["title"] == expected_title

@step("I update the task status to <status>")
def update_task_status(status):
    """Update task status."""
    assert context.task_id is not None
    update_data = {"status": status}
    context.response = client.put(f"/api/v1/tasks/{context.task_id}", json=update_data)

@step("The task status should be <expected_status>")
def verify_task_status(expected_status):
    """Verify task status."""
    task = context.response.json()
    assert task["status"] == expected_status

@step("I delete the task")
def delete_task():
    """Delete task."""
    assert context.task_id is not None
    context.response = client.delete(f"/api/v1/tasks/{context.task_id}")

@step("The task should be deleted successfully")
def verify_task_deleted():
    """Verify task was deleted successfully."""
    assert context.response.status_code == 204

@step("I try to get the deleted task")
def get_deleted_task():
    """Try to get deleted task."""
    context.response = client.get(f"/api/v1/tasks/{context.task_id}")

@step("I should receive a not found error")
def verify_not_found_error():
    """Verify not found error."""
    assert context.response.status_code == 404

@step("I create a task with invalid data")
def create_invalid_task():
    """Create task with invalid data."""
    task_data = {"title": ""}  # Empty title should be invalid
    context.response = client.post("/api/v1/tasks/", json=task_data)

@step("I should receive a validation error")
def verify_validation_error():
    """Verify validation error."""
    assert context.response.status_code == 422