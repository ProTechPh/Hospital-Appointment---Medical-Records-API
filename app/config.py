from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    database_url: str
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    upload_dir: str = "app/static/medical_records"
    max_upload_size: int = 10485760

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()

