"""Geração de alertas visuais a partir das condições climáticas + risco."""
from __future__ import annotations

from app.schemas.reading import Alert
from app.services.risk_engine import RISK_HIGH, RISK_MEDIUM, RiskResult


def build_alerts(
    temperature: float,
    humidity: float,
    wind_speed: float,
    risk: RiskResult,
) -> list[Alert]:
    """Deriva uma lista de alertas a partir das medições e do risco."""
    alerts: list[Alert] = []

    if temperature > 35 and humidity < 40:
        alerts.append(
            Alert(
                severity="critical",
                icon="⚠️",
                message="Risco elevado de seca",
            )
        )

    if temperature > 32 and humidity < 45 and wind_speed > 15:
        alerts.append(
            Alert(
                severity="critical",
                icon="🔥",
                message="Condições favoráveis para queimadas",
            )
        )

    if temperature > 38:
        alerts.append(
            Alert(
                severity="warning",
                icon="🌡️",
                message="Temperatura extrema detectada",
            )
        )

    if humidity < 30:
        alerts.append(
            Alert(
                severity="warning",
                icon="💧",
                message="Umidade do ar criticamente baixa",
            )
        )

    # Garante feedback mesmo em condição normal.
    if not alerts:
        if risk.level == RISK_HIGH:
            alerts.append(
                Alert(severity="warning", icon="⚠️", message="Monitoramento intensificado")
            )
        elif risk.level == RISK_MEDIUM:
            alerts.append(
                Alert(severity="info", icon="🛰️", message="Condições sob observação")
            )
        else:
            alerts.append(
                Alert(severity="info", icon="✅", message="Condições dentro da normalidade")
            )

    return alerts
