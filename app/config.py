from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str = "sqlite:///./tasks.db"
    
    api_v1_str: str = "/api/v1"
    project_name: str = "Task Manager"
    
    testing: bool = False
    
    log_level: str = "INFO"
    
    class Config:
        env_file = ".env"

settings = Settings()