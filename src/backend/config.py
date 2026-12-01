from pydantic_settings import BaseSettings
from typing import Optional
import os
from pathlib import Path

# Get the backend directory
BACKEND_DIR = Path(__file__).parent


class Settings(BaseSettings):
    # App
    app_name: str = "Icelandic Driving Theory API"
    debug: bool = True
    api_prefix: str = "/api/v1"
    
    # Database
    database_url: str = f"sqlite+aiosqlite:///{BACKEND_DIR}/driving_theory.db"
    # For PostgreSQL: postgresql+asyncpg://user:pass@host:port/dbname
    
    # Security
    secret_key: str = "dev-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30 * 24 * 60  # 30 days
    
    # CORS
    cors_origins: list[str] = ["http://localhost:5173", "http://localhost:3000", "http://127.0.0.1:5173"]
    
    # Admin
    admin_email: str = "admin@example.com"
    admin_password: str = "admin123"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()