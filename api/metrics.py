from prometheus_client import Counter

INFERENCE_COUNTER = Counter(
    "ai_inference_requests_total",
    "Total inference requests"
)