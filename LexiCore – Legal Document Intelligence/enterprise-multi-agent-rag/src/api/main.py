"""FastAPI application entrypoint."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from src.core.config import get_settings
from src.core.database import Base,engine
from src.models import entities,legal_entities  # noqa: F401
from src.api.v1.router import router as v1_router

settings=get_settings()
@asynccontextmanager
async def lifespan(_app):
    if settings.app_env=="development":Base.metadata.create_all(bind=engine)
    yield

app=FastAPI(title=settings.app_name,version="0.2.0",description="AI-assisted legal document analysis; not legal advice",lifespan=lifespan)
app.add_middleware(CORSMiddleware,allow_origins=settings.allowed_origins,allow_credentials=True,allow_methods=["GET","POST","PUT","PATCH","DELETE"],allow_headers=["Authorization","Content-Type"])


@app.get("/health",tags=["health"])
def health():return {"status":"ok","service":settings.app_name}

app.include_router(v1_router,prefix="/api/v1")
