"""FastAPI application factory."""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.api.exception_handlers import register_exception_handlers
from src.api.middleware.cors import configure_cors, register_http_middlewares
from src.api.v1.router import api_v1_router
from src.core.lifecycle import lifecycle_manager
from src.core.settings import get_settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    lifecycle_manager.startup()
    yield
    lifecycle_manager.shutdown()


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title=settings.APP_NAME,
        version="0.1.0",
        lifespan=lifespan,
    )
    configure_cors(app)
    register_http_middlewares(app, max_requests=240)
    register_exception_handlers(app)
    app.include_router(api_v1_router, prefix=settings.API_V1_PREFIX)
    return app
