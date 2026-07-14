from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Async Job Processing System"
    APP_ENV: str = "development"
    DEBUG: bool = True

    DATABASE_URL: str
    REDIS_URL: str
    CELERY_BROKER_URL: str
    CELERY_RESULT_BACKEND: str

    DEFAULT_MAX_RETRIES: int = 3
    DEFAULT_RETRY_DELAY: int = 10

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()