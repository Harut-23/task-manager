class TaskManagerException(Exception):
    """Base exception for task manager."""
    pass

class TaskNotFoundError(TaskManagerException):
    """Raised when task is not found."""
    pass

class ValidationError(TaskManagerException):
    """Raised when validation fails."""
    pass