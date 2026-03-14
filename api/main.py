from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel
import time
import logging
import os
from pathlib import Path

from prometheus_client import generate_latest
from api.metrics import INFERENCE_COUNTER, INFERENCE_LATENCY, HEALTH_COUNTER

from api.chat_endpoint import router as chat_router
from api.rag_endpoint import router as rag_router
from api.documents_endpoint import router as docs_router

from api.llm_gateway import infer as run_llm


def _resolve_app_version() -> str:
    env_version = os.getenv("APP_VERSION")
    if env_version:
        return env_version

    version_file = Path(__file__).resolve().parents[1] / "VERSION"
    try:
        return version_file.read_text(encoding="utf-8").strip()
    except OSError:
        return "dev"


app = FastAPI(
    title="AI DevOps Platform",
    version=_resolve_app_version()
)

# register routers
app.include_router(chat_router)
app.include_router(rag_router)
app.include_router(docs_router)
    
class PromptRequest(BaseModel):
    prompt: str

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

@app.get("/")
def health():
    HEALTH_COUNTER.inc()
    return {"status": "AI DevOps Platform running"}

@app.post("/infer")
def infer(request: PromptRequest):
    start_time = time.time()
    try:
        response = run_llm(request.prompt)
    except Exception as e:
        logger.error(f"LLM inference failed: {e}")

        raise HTTPException(
            status_code=500,
            detail="LLM backend error"
        )
    latency = time.time() - start_time

    INFERENCE_COUNTER.labels(model="mock").inc()
    INFERENCE_LATENCY.labels(model="mock").observe(latency)

    return {
        "prompt": request.prompt,
        "response": response
    }

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")