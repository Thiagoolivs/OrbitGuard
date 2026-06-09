"""Schemas Pydantic para Leitura climática e respostas de monitoramento."""
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ReadingBase(BaseModel):
    temperature: float
    humidity: float
    wind_speed: float | None = None
    risk_score: float
    risk_level: str


class ReadingRead(ReadingBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    region_id: int
    recorded_at: datetime


class ReadingHistoryRow(BaseModel):
    """Linha achatada para a tabela de histórico do frontend."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    region_name: str
    temperature: float
    humidity: float
    risk_level: str
    risk_score: float
    recorded_at: datetime


class Alert(BaseModel):
    """Alerta visual derivado das condições climáticas."""

    severity: str  # info | warning | critical
    icon: str
    message: str


class MonitoringSnapshot(BaseModel):
    """Estado atual de uma região: indicadores + risco + alertas."""

    region_id: int
    region_name: str
    state: str
    latitude: float
    longitude: float

    temperature: float
    humidity: float
    wind_speed: float | None = None

    risk_score: float
    risk_level: str
    status_label: str
    alerts: list[Alert] = []
    recorded_at: datetime
