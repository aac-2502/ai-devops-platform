from prometheus_client import Counter, Histogram

Counter(
    "ai_inference_requests_total",
    "Total inference requests",
    ["model"]
)


INFERENCE_COUNTER = Counter(
    "ai_inference_requests_total",
    "Total inference requests"
)

INFERENCE_LATENCY = Histogram(
    "ai_inference_latency_seconds",
    "Inference latency in seconds"
)

HEALTH_COUNTER = Counter(
    "health_requests_total",
    "Health endpoint calls"
)