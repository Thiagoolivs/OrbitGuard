"""OrbitGuard AI — entrypoint da aplicação FastAPI."""
from __future__ import annotations

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.router import api_router
from app.core.config import settings
from app.db.init_db import init_db

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("orbitguard")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Inicializa o banco (tabelas + seed) no startup."""
    logger.info("Iniciando OrbitGuard AI...")
    init_db()
    yield
    logger.info("Encerrando OrbitGuard AI.")


app = FastAPI(
    title=settings.APP_NAME,
    version="0.1.0",
    description="Plataforma de monitoramento climático baseada em dados satelitais e IA.",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix=settings.API_V1_PREFIX)


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    """Healthcheck simples para Docker / load balancer."""
    return {"status": "ok", "service": settings.APP_NAME}
