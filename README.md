# Task Manager API

A FastAPI-based task management system with CRUD operations, comprehensive testing using Gauge framework, and modern Python best practices.

## Features

- ✅ **CRUD Operations**: Create, Read, Update, Delete tasks
- ✅ **Task Statuses**: создано (created), в работе (in progress), завершено (completed)
- ✅ **FastAPI**: High-performance async API framework
- ✅ **Pydantic**: Data validation and serialization
- ✅ **SQLAlchemy**: ORM with database migrations
- ✅ **Gauge Testing**: BDD-style acceptance tests
- ✅ **Unit Tests**: pytest with coverage reporting
- ✅ **Docker**: Containerized application
- ✅ **Swagger Documentation**: Interactive API documentation
- ✅ **Code Quality**: Black, isort, flake8, mypy

## Quick Start

### Using Docker (Recommended)


# Clone the repository
git clone <repository-url> cd task-manager
# Start the application with PostgreSQL
docker-compose up -d
# Run tests
docker-compose run test
# View logs
docker-compose logs -f app

### Manual Setup

# Install dependencies
pip install -r requirements.txt pip install -r requirements-dev.txt
# Set up environment variables
cp .env.example .env
# Run database migrations
alembic upgrade head
# Start the application
uvicorn app.main:app --reload
# Run tests
pytest gauge run specs



## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/tasks/` | Create new task |
| GET | `/api/v1/tasks/` | Get all tasks |
| GET | `/api/v1/tasks/{id}` | Get task by ID |
| PUT | `/api/v1/tasks/{id}` | Update task |
| DELETE | `/api/v1/tasks/{id}` | Delete task |
| GET | `/health` | Health check |
| GET | `/docs` | Swagger documentation |

## Task Model

json { "id": "uuid4", "title": "string", "description": "string", "status": "создано" | "в работе" | "завершено" }


## Testing

### Unit Tests (pytest)
```bash
pytest --cov=app --cov-report=html
```

### Acceptance Tests (Gauge)
