"""Serviço climático: integração com a API gratuita Open-Meteo.

Responsabilidade única: dada uma coordenada, retornar os dados climáticos
atuais. Mantém o domínio desacoplado do provedor externo — trocar de
provedor exige alterar apenas este arquivo.
"""
from __future__ import annotations

import logging
from dataclasses import dataclass

import httpx

from app.core.config import settings

logger = logging.getLogger(__name__)


@dataclass(slots=True)
class WeatherData:
    """Dados climáticos normalizados do provedor."""

    temperature: float  # °C
    humidity: float  # %
    wind_speed: float  # km/h


class WeatherServiceError(RuntimeError):
    """Falha ao obter dados climáticos do provedor externo."""


async def fetch_current_weather(latitude: float, longitude: float) -> WeatherData:
    """Consulta o clima atual no Open-Meteo para a coordenada informada.

    Em caso de falha de rede, lança WeatherServiceError para que a camada
    de API decida o fallback (ex.: usar última leitura conhecida).
    """
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "timezone": "auto",
    }

    try:
        async with httpx.AsyncClient(timeout=settings.WEATHER_TIMEOUT_SECONDS) as client:
            response = await client.get(settings.OPEN_METEO_URL, params=params)
            response.raise_for_status()
            payload = response.json()
    except (httpx.HTTPError, ValueError) as exc:  # rede ou JSON inválido
        logger.warning("Falha ao consultar Open-Meteo: %s", exc)
        raise WeatherServiceError(str(exc)) from exc

    current = payload.get("current") or {}
    try:
        return WeatherData(
            temperature=float(current["temperature_2m"]),
            humidity=float(current["relative_humidity_2m"]),
            wind_speed=float(current.get("wind_speed_10m", 0.0)),
        )
    except (KeyError, TypeError, ValueError) as exc:
        logger.warning("Resposta inesperada do Open-Meteo: %s", payload)
        raise WeatherServiceError("Formato de resposta inválido") from exc
