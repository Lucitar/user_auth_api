from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SECRET_KEY: str = "random_strong_secret"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

settings = Settings()