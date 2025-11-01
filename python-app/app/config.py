import os
import json
from dotenv import load_dotenv

load_dotenv()


class Settings:
    PORT: int = int(os.getenv("PORT", 4000))
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")

    try:
        cors_origins = os.getenv(
            "CORS_ORIGINS", '["http://localhost:5173", "http://localhost:4000"]'
        )
        CORS_ORIGINS = json.loads(cors_origins)
    except json.JSONDecodeError:
        CORS_ORIGINS = ["http://localhost:5173", "http://localhost:4000"]

    API_PREFIX: str = "/api"

    @classmethod
    def get_settings(cls):
        return cls()
    
settings = Settings()
