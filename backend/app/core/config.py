from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # --- Application ---
    PROJECT_NAME: str = "Materials Optimization MVP"
    ENVIRONMENT: str = "development"

    # --- Database ---
    DATABASE_URL: str

    # --- CORS ---
    # Comma-separated list of allowed origins. Set to your Render frontend URL in production.
    ALLOWED_ORIGINS: str = "http://localhost:8501"

    # --- API Security ---
    # Disable Swagger UI and ReDoc in production
    DOCS_ENABLED: bool = True

    @property
    def cors_origins(self) -> List[str]:
        return [origin.strip() for origin in self.ALLOWED_ORIGINS.split(",") if origin.strip()]

    @property
    def is_production(self) -> bool:
        return self.ENVIRONMENT == "production"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
