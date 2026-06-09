"""Agrega todas as rotas da API v1."""
from fastapi import APIRouter

from app.api.routes import monitoring, readings, regions

api_router = APIRouter()
api_router.include_router(regions.router)
api_router.include_router(monitoring.router)
api_router.include_router(readings.router)
