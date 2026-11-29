from functools import lru_cache
from typing import Annotated
from pathlib import Path
from fastapi import Depends
from pydantic_settings import BaseSettings, SettingsConfigDict

root_path = Path(__name__).resolve().parent

class Settings(BaseSettings):
    token: str = "7892132958:AAEWQF6L8vN0OnEeMootHWJLozgEU4Lb2yk"
    db_folder: Path = root_path / "database"

    model_config = SettingsConfigDict(env_file=".env")

@lru_cache
def get_settings():
    return Settings()

settings_dependency = Annotated[Settings, Depends(get_settings)]