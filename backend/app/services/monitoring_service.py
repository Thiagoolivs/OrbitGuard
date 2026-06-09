"""Caso de uso de monitoramento.

Orquestra os serviços do domínio: obtém o clima (Open-Meteo), avalia o risco,
gera alertas, persiste a leitura e devolve um snapshot pronto para o frontend.
"""
from __future__ import annotations

import logging

from sqlalchemy.orm import Session

from app.models.reading import Reading
from app.models.region import Region
from app.schemas.reading import MonitoringSnapshot
from app.services.alert_service import build_alerts
from app.services.risk_engine import get_risk_engine
from app.services.weather_service import WeatherServiceError, fetch_current_weather

logger = logging.getLogger(__name__)


async def monitor_region(db: Session, region: Region, persist: bool = True) -> MonitoringSnapshot:
    """Executa um ciclo de monitoramento para uma região.

    Se o provedor climático falhar, recorre à última leitura conhecida.
    """
    try:
        weather = await fetch_current_weather(region.latitude, region.longitude)
    except WeatherServiceError:
        last = (
            db.query(Reading)
            .filter(Reading.region_id == region.id)
            .order_by(Reading.recorded_at.desc())
            .first()
        )
        if last is None:
            raise  # nada para mostrar — propaga para a API responder 503
        logger.info("Usando última leitura conhecida para %s", region.name)
        return _snapshot_from_reading(region, last)

    risk = get_risk_engine().evaluate(
        weather.temperature, weather.humidity, weather.wind_speed
    )
    alerts = build_alerts(
        weather.temperature, weather.humidity, weather.wind_speed, risk
    )

    reading = Reading(
        region_id=region.id,
        temperature=weather.temperature,
        humidity=weather.humidity,
        wind_speed=weather.wind_speed,
        risk_score=risk.score,
        risk_level=risk.level,
    )

    if persist:
        db.add(reading)
        db.commit()
        db.refresh(reading)

    return MonitoringSnapshot(
        region_id=region.id,
        region_name=region.name,
        state=region.state,
        latitude=region.latitude,
        longitude=region.longitude,
        temperature=weather.temperature,
        humidity=weather.humidity,
        wind_speed=weather.wind_speed,
        risk_score=risk.score,
        risk_level=risk.level,
        status_label=risk.status_label,
        alerts=alerts,
        recorded_at=reading.recorded_at,
    )


def _snapshot_from_reading(region: Region, reading: Reading) -> MonitoringSnapshot:
    """Reconstrói um snapshot a partir de uma leitura persistida (fallback)."""
    from app.services.risk_engine import RiskResult, STATUS_LABELS

    risk = RiskResult(
        score=reading.risk_score,
        level=reading.risk_level,
        status_label=STATUS_LABELS.get(reading.risk_level, "DESCONHECIDO"),
    )
    alerts = build_alerts(
        reading.temperature, reading.humidity, reading.wind_speed or 0.0, risk
    )
    return MonitoringSnapshot(
        region_id=region.id,
        region_name=region.name,
        state=region.state,
        latitude=region.latitude,
        longitude=region.longitude,
        temperature=reading.temperature,
        humidity=reading.humidity,
        wind_speed=reading.wind_speed,
        risk_score=reading.risk_score,
        risk_level=reading.risk_level,
        status_label=risk.status_label,
        alerts=alerts,
        recorded_at=reading.recorded_at,
    )
