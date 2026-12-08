"""
Configuration management for the LangChain Gemini project.
Uses Pydantic Settings for type-safe environment variable handling.
"""
from functools import lru_cache
from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Gemini API Configuration
    gemini_api_key: str = Field(..., description="Google Gemini API Key")

    # Server Configuration
    host: str = Field(default="0.0.0.0", description="Server host")
    port: int = Field(default=8000, description="Server port")
    debug: bool = Field(default=True, description="Debug mode")

    # LangSmith Configuration (Optional)
    langchain_tracing_v2: bool = Field(default=False, description="Enable LangSmith tracing")
    langchain_endpoint: str = Field(default="https://api.smith.langchain.com", description="LangSmith endpoint")
    langchain_api_key: Optional[str] = Field(default=None, description="LangSmith API Key")
    langchain_project: str = Field(default="langchain-gemini-mini-project", description="LangSmith project name")

    # Model Configuration
    model_name: str = Field(default="gemini-3.5-flash-lite", description="Gemini model to use")
    temperature: float = Field(default=0.7, description="Model temperature")
    max_tokens: int = Field(default=2048, description="Maximum tokens in response")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()


# Global settings instance
settings = get_settings()