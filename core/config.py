import os
from dataclasses import dataclass
from functools import lru_cache


def _env_float(name: str, default: float) -> float:
    raw_value = os.getenv(name)

    if raw_value is None:
        return default

    try:
        return float(raw_value)
    except ValueError:
        return default


@dataclass(frozen=True)
class Settings:
    llm_url: str
    rag_backend_url: str
    model_name: str
    request_timeout_seconds: float
    llm_strict: bool


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    model_name = os.getenv("OLLAMA_MODEL", "llama3")

    return Settings(
        llm_url=os.getenv("LLM_URL", "http://localhost:8000/v1/completions"),
        rag_backend_url=os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate"),
        model_name=model_name,
        request_timeout_seconds=_env_float("OLLAMA_TIMEOUT_SECONDS", 10.0),
        llm_strict=os.getenv("LLM_STRICT", "false").lower() == "true",
    )
