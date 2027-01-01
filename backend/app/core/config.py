from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, field_validator
from typing import List
import json

class Settings(BaseSettings):
    PROJECT_NAME: str = "Student Performance Hub"
    API_V1_STR: str = "/api/v1"
    ENVIRONMENT: str = "development"
    
    # Database
    DATABASE_URL: str
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # Vector Database
    VECTOR_DB_HOST: str = "localhost"
    
    # Security
    SECRET_KEY: str = Field(min_length=32)
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=30, ge=1, le=60)
    
    # CORS
    BACKEND_CORS_ORIGINS: List[str] = ["http://localhost:3000"]
    
    @field_validator("SECRET_KEY")
    @classmethod
    def reject_placeholder(cls, value: str):
        if value.startswith("your-secret-key") or len(set(value)) < 12:
            raise ValueError("Set a unique random signing secret")
        return value

    @field_validator("BACKEND_CORS_ORIGINS")
    @classmethod
    def reject_wildcard(cls, origins):
        if "*" in origins:
            raise ValueError("Wildcard CORS origins are not permitted")
        return origins

    model_config = SettingsConfigDict(case_sensitive=True, env_file=".env", extra="ignore")
        
    @property
    def cors_origins(self) -> List[str]:
        """Parse CORS origins from string if needed"""
        if isinstance(self.BACKEND_CORS_ORIGINS, str):
            return json.loads(self.BACKEND_CORS_ORIGINS)
        return self.BACKEND_CORS_ORIGINS

settings = Settings()
