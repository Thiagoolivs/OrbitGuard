"""Base declarativa do SQLAlchemy 2.0.

Todos os modelos ORM herdam de `Base`. Importe os modelos em
`app.db.init_db` para que sejam registrados no metadata antes do create_all.
"""
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Classe base para todos os modelos ORM."""

    pass
