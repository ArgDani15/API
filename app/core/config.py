from pydantic import BaseSettings

class Config(BaseSettings):
    DATABASE_URL: str = "sqlite:///./dev.db"
    APP_NAME: str = "API FastAPI Ejemplo"

    class Config:
        env_file = ".env"

config = Config()
