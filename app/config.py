from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra='ignore'
    )
    
    # GROQ_API_KEY : str
    MONGODB_URI : str
    DATABASE_NAME : str
    DATABASE_TABLE : str
    
    
    
settings = Settings()
# print(settings.GROQ_API_KEY)