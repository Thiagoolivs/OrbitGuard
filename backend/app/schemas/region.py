"""Schemas Pydantic para Região."""
from pydantic import BaseModel, ConfigDict


class RegionBase(BaseModel):
    name: str
    state: str
    latitude: float
    longitude: float


class RegionCreate(RegionBase):
    pass


class RegionRead(RegionBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
