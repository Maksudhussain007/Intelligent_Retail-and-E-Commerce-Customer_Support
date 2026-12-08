"""CORS, request logging, and rate limiting middleware."""

import time
import uuid

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from src.core.settings import get_settings
from src.llm.rate_limiter import RateLimiter


def configure_cors(app: FastAPI) -> None:
    settings = get_settings()
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )


def register_http_middlewares(app: FastAPI, max_requests: int = 240) -> None:
    limiter = RateLimiter(max_requests=max_requests, window_seconds=60.0)

    @app.middleware("http")
    async def request_logging_and_rate_limit(request: Request, call_next):
        client_ip = request.client.host if request.client else "unknown"
        limiter.check_and_record(client_ip)
        req_id = request.headers.get("X-Request-ID") or str(uuid.uuid4())
        start = time.perf_counter()
        response = await call_next(request)
        elapsed_ms = round((time.perf_counter() - start) * 1000.0, 2)
        response.headers["X-Request-ID"] = req_id
        response.headers["X-Response-Time-Ms"] = str(elapsed_ms)
        return response
