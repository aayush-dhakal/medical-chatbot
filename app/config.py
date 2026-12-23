import os
import certifi
from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

# --- AUTOMATIC SSL FIX FOR CONDA/PYTHON ENVIRONMENTS ---
# for windows
ssl_cert = os.environ.get("SSL_CERT_FILE")
if ssl_cert and not os.path.exists(ssl_cert):
    os.environ["SSL_CERT_FILE"] = certifi.where()
elif not ssl_cert:
    os.environ["SSL_CERT_FILE"] = certifi.where()
# --------------------------------------------------------

load_dotenv()


# pydantic-settings is a Python library built on Pydantic v2 that loads, parses, and validates application configuration from environment variables, .env files, CLI arguments, secrets, and config files (JSON, TOML, YAML).
class Settings(BaseSettings):
    openai_api_key: str = ""  # keep secret keys empty, just validate the type
    pinecone_api_key: str = ""
    tavily_api_key: str = ""
    pinecone_index: str = "medical-agent-demo"
    openai_chat_model: str = "gpt-4.1-mini"
    openai_embed_model: str = "text-embedding-3-small"
    openai_vision_model: str = "gpt-4.1-mini"
    api_token: str = ""
    allowed_origins: str = "http://localhost:8000,http://127.0.0.1:8000"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
