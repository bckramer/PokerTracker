from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "PokerTracker API"
    debug: bool = False
    cors_origins: list[str] = ["http://localhost:3000", "http://localhost:5500", "http://127.0.0.1:5500"]

    class Config:
        env_file = ".env"


settings = Settings()
