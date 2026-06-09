"""Inicialização do banco: cria tabelas e popula regiões padrão (seed).

Em um MVP usamos `create_all` por simplicidade. Para produção, migre para
Alembic (ver docs/ROADMAP.md).
"""
import logging

from sqlalchemy.orm import Session

# Importar modelos garante que estejam registrados no metadata da Base.
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.models.reading import Reading  # noqa: F401  (registro no metadata)
from app.models.region import Region

logger = logging.getLogger(__name__)

# Regiões monitoradas no MVP (capitais distribuídas pelo Brasil).
DEFAULT_REGIONS: list[dict] = [
    {"name": "São Paulo", "state": "SP", "latitude": -23.5505, "longitude": -46.6333},
    {"name": "Manaus", "state": "AM", "latitude": -3.1190, "longitude": -60.0217},
    {"name": "Porto Alegre", "state": "RS", "latitude": -30.0346, "longitude": -51.2177},
    {"name": "Recife", "state": "PE", "latitude": -8.0476, "longitude": -34.8770},
]


def create_tables() -> None:
    """Cria todas as tabelas declaradas nos modelos."""
    Base.metadata.create_all(bind=engine)
    logger.info("Tabelas criadas/validadas com sucesso.")


def seed_regions(db: Session) -> None:
    """Insere as regiões padrão caso ainda não existam."""
    existing = {r.name for r in db.query(Region).all()}
    created = 0
    for data in DEFAULT_REGIONS:
        if data["name"] not in existing:
            db.add(Region(**data))
            created += 1
    if created:
        db.commit()
    logger.info("Seed de regiões concluído (%d novas).", created)


def init_db() -> None:
    """Ponto de entrada chamado no startup da aplicação."""
    create_tables()
    db = SessionLocal()
    try:
        seed_regions(db)
    finally:
        db.close()
