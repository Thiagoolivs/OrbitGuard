"""Rotas de Regiões."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.region import Region
from app.schemas.region import RegionRead

router = APIRouter(prefix="/regions", tags=["regions"])


@router.get("", response_model=list[RegionRead])
def list_regions(db: Session = Depends(get_db)) -> list[Region]:
    """Lista todas as regiões monitoradas."""
    return db.query(Region).order_by(Region.name).all()
