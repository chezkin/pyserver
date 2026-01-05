"""
קונפיגורציה בסיסית לאפליקציה
"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """הגדרות האפליקציה"""
    app_name: str = "My Python Project API"
    app_version: str = "0.1.0"
    debug: bool = True

    class Config:
        env_file = ".env"


settings = Settings()

