from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from openai import OpenAI
BASE_DIR = Path(__file__).resolve().parents[2]

class Settings(BaseSettings):
    # Application
    APP_NAME: str = "AutoPostIn API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    # Database
    DATABASE_URL: str | None = None
    SUPABASE_URL: str
    SUPABASE_JWKS_URL: str
    SUPABASE_SERVICE_ROLE_KEY: str
    SUPABASE_BUCKET: str

    # JWT Authentication
    SECRET_KEY: str | None = None
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # AI
    OPENAI_API_KEY: str | None = None
    GEMINI_API_KEY: str | None = None
    NVIDIA_API_KEY: str | None = None
    GROQ_API_KEY: str | None = None

    # CORS
    CORS_ORIGINS: str

    @property
    def cors_origins(self) -> list[str]:
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",") if origin.strip()]


    # Environment Configuration
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
# https://api.groq.com/openai/v1
client_01 = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=settings.NVIDIA_API_KEY,
)

client_02 = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=settings.GROQ_API_KEY,
)

GENERAL_MODEL = "nvidia/nemotron-4-340b-instruct"
NVIDIA_MODEL = "nvidia/nemotron-3-ultra-550b-a55b"
GROQ_MODEL_V1 = "llama-3.3-70b-versatile"
GROQ_MODEL_V2 = "llama-3.1-8b-instant"


# print("Testing NVIDIA...")

# models = client_01.models.list()

# for model in models:
#     print(model.id)

# print("NVIDIA works")
# print("Testing Groq...")

# models2 = client_02.models.list()

# for model in models2:
#     print(model.id)

# print("Groq works")