"""Prometheus metrics endpoint."""
from fastapi import APIRouter, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

router = APIRouter(tags=["metrics"])

http_requests = Counter("adye_http_requests_total", "Total HTTP requests",
                        ["method", "path", "status"])
search_latency = Histogram("adye_search_latency_seconds", "Search latency seconds")


@router.get("/metrics")
async def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
