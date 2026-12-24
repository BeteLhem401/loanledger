from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent.parent   # the backend folder


class Settings(BaseSettings):
    app_name: str = "LoanLedger"
    data_dir: Path = BASE_DIR / "data"
    allowed_origins: list[str] = ["http://localhost:5500", "http://127.0.0.1:5500"]

    model_config = SettingsConfigDict(env_file=BASE_DIR / ".env")


settings = Settings()