import time
import logging
from contextlib import asynccontextmanager
from app.routers import tasks
from app.config import settings
from fastapi import FastAPI, Request
from app.database import create_tables
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from app.exceptions import TaskManagerException

logging.basicConfig(
    level=getattr(logging, settings.log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting up...")
    create_tables()
    logger.info("Database tables created")
    yield
    logger.info("Shutting down...")

app = FastAPI(
    title=settings.project_name,
    description="A simple task management API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    
    logger.info(
        f"{request.method} {request.url.path} - "
        f"Status: {response.status_code} - "
        f"Time: {process_time:.4f}s"
    )
    return response

@app.exception_handler(TaskManagerException)
async def task_manager_exception_handler(request: Request, exc: TaskManagerException):
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc)}
    )

app.include_router(tasks.router, prefix=settings.api_v1_str)


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}

@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Welcome to Task Manager API",
        "docs": "/docs",
        "health": "/health"
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="localhost",
        port=8000,
        log_level="info",
        access_log=True,
        timeout_graceful_shutdown=30,
        limit_concurrency=1000,
        limit_max_requests=1000,
        backlog=2048
    )

