from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "FreeSWITCH Call Gateway"
    database_url: str = "sqlite+aiosqlite:///./calls.db"

    class Config:
        env_file = ".env"

settings = Settings()
