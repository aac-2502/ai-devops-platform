from prometheus_client import Counter, Histogram

INFERENCE_COUNTER = Counter(
    "ai_inference_requests_total",
    "Total inference requests",
    ["model"]
)

INFERENCE_LATENCY = Histogram(
    "ai_inference_latency_seconds",
    "Inference latency in seconds",
    ["model"]
)

HEALTH_COUNTER = Counter(
    "health_requests_total",
    "Health endpoint calls"
)