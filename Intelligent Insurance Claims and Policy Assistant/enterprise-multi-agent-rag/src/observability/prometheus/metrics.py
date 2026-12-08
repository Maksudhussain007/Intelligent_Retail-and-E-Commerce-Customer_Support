"""Prometheus metrics exporter."""

try:
    from prometheus_client import Counter, Histogram

    QUERY_COUNTER = Counter("insurance_rag_queries_total", "Total RAG queries", ["tenant_id", "intent"])
    QUERY_LATENCY = Histogram("insurance_rag_query_latency_seconds", "RAG query latency")
except ImportError:
    QUERY_COUNTER = None
    QUERY_LATENCY = None


def record_query_metric(tenant_id: str, intent: str, latency_seconds: float) -> None:
    if QUERY_COUNTER is not None:
        QUERY_COUNTER.labels(tenant_id=tenant_id, intent=intent).inc()
    if QUERY_LATENCY is not None:
        QUERY_LATENCY.observe(latency_seconds)
