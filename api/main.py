from fastapi import FastAPI
from fastapi.responses import Response
from pydantic import BaseModel
import time

from prometheus_client import generate_latest
from api.metrics import INFERENCE_COUNTER, INFERENCE_LATENCY, HEALTH_COUNTER

from api.chat_endpoint import router as chat_router
from api.rag_endpoint import router as rag_router
from api.documents_endpoint import router as docs_router

from api.llm_gateway import infer as run_llm


app = FastAPI(
    title="AI DevOps Platform",
    version="0.1.0"
)

# register routers
app.include_router(chat_router)
app.include_router(rag_router)
app.include_router(docs_router)

try:
    from api.llm_gateway import infer as run_llm
except ImportError:
    from .llm_client import run_llm
    
class PromptRequest(BaseModel):
    prompt: str

@app.get("/")
def health():
    HEALTH_COUNTER.inc()
    return {"status": "AI DevOps Platform running"}

@app.post("/infer")
def infer(request: PromptRequest):
    start_time = time.time()
    response = run_llm(request.prompt)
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