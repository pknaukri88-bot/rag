import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    docs_dir: str = os.getenv("DOCS_DIR", "./data")
    chroma_dir: str = os.getenv("CHROMA_DIR", "./chroma_db")
    top_k: int = int(os.getenv("TOP_K", "4"))
    openai_api_key: str | None = os.getenv("OPENAI_API_KEY") or None
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")


settings = Settings()
