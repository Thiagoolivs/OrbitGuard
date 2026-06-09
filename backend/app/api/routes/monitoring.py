"""Rotas de Monitoramento: dispara ciclos e devolve snapshots atuais."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.region import Region
from app.schemas.reading import MonitoringSnapshot
from app.services.monitoring_service import monitor_region
from app.services.weather_service import WeatherServiceError

router = APIRouter(prefix="/monitoring", tags=["monitoring"])


@router.get("/snapshot", response_model=list[MonitoringSnapshot])
async def snapshot_all(db: Session = Depends(get_db)) -> list[MonitoringSnapshot]:
    """Executa o monitoramento de TODAS as regiões e retorna os snapshots.

    Cada chamada consulta o Open-Meteo, calcula o risco, gera alertas e grava
    uma leitura no histórico.
    """
    regions = db.query(Region).order_by(Region.name).all()
    snapshots: list[MonitoringSnapshot] = []
    for region in regions:
        try:
            snapshots.append(await monitor_region(db, region))
        except WeatherServiceError:
            # Sem dados atuais nem histórico para a região — ignora silenciosamente.
            continue

    if not snapshots:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Serviço climático indisponível e sem histórico.",
        )
    return snapshots


@router.get("/snapshot/{region_id}", response_model=MonitoringSnapshot)
async def snapshot_one(
    region_id: int, db: Session = Depends(get_db)
) -> MonitoringSnapshot:
    """Monitoramento de uma região específica."""
    region = db.get(Region, region_id)
    if region is None:
        raise HTTPException(status_code=404, detail="Região não encontrada")
    try:
        return await monitor_region(db, region)
    except WeatherServiceError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Serviço climático indisponível.",
        ) from exc
