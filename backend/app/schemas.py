"""Schémas Pydantic exposés par l'API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class CommuneOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    insee: str
    name: str
    postcode: str
    department: str
    population: int | None
    lat: float
    lon: float


class ParameterResult(BaseModel):
    code: str
    label: str
    value: float | None
    unit: str
    limit_value: float | None
    sampled_at: datetime
    status: str        # conforme | non_conforme | sans_limite
    explanation: str   # en langage clair (voir services/quality.py)


class WaterQuality(BaseModel):
    insee: str
    network_name: str | None
    last_sample: datetime | None
    verdict: str            # bonne | a_surveiller | non_conforme | inconnue
    verdict_text: str
    parameters: list[ParameterResult]
    source: str


class Restriction(BaseModel):
    insee: str
    level: str               # aucune | vigilance | alerte | alerte_renforcee | crise
    label: str
    mock: bool
