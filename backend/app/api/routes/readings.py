"""Rotas de Histórico (leituras persistidas)."""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.reading import Reading
from app.models.region import Region
from app.schemas.reading import ReadingHistoryRow

router = APIRouter(prefix="/readings", tags=["readings"])


@router.get("/history", response_model=list[ReadingHistoryRow])
def get_history(
    limit: int = Query(50, ge=1, le=500),
    region_id: int | None = Query(None),
    db: Session = Depends(get_db),
) -> list[ReadingHistoryRow]:
    """Retorna as leituras mais recentes (tabela de histórico do dashboard)."""
    query = (
        db.query(
            Reading.id,
            Region.name.label("region_name"),
            Reading.temperature,
            Reading.humidity,
            Reading.risk_level,
            Reading.risk_score,
            Reading.recorded_at,
        )
        .join(Region, Reading.region_id == Region.id)
        .order_by(Reading.recorded_at.desc())
    )
    if region_id is not None:
        query = query.filter(Reading.region_id == region_id)

    rows = query.limit(limit).all()
    return [ReadingHistoryRow.model_validate(row) for row in rows]
