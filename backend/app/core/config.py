"""Configuração central da aplicação.

Carrega variáveis de ambiente usando pydantic-settings, mantendo um único
ponto de verdade para configuração (Clean Architecture simplificada).
"""
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configurações da aplicação lidas de variáveis de ambiente / .env."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # Metadados
    APP_NAME: str = "OrbitGuard AI"
    API_V1_PREFIX: str = "/api/v1"
    DEBUG: bool = True

    # Banco de dados
    DATABASE_URL: str = (
        "postgresql+psycopg2://orbitguard:orbitguard@db:5432/orbitguard"
    )

    # Serviço climático (Open-Meteo)
    OPEN_METEO_URL: str = "https://api.open-meteo.com/v1/forecast"
    WEATHER_TIMEOUT_SECONDS: float = 10.0

    # CORS — origem do frontend
    CORS_ORIGINS: list[str] = [
        "http://localhost:5173",
        "http://localhost:3000",
        "http://127.0.0.1:5173",
    ]


@lru_cache
def get_settings() -> Settings:
    """Retorna instância única (cache) das configurações."""
    return Settings()


settings = get_settings()
