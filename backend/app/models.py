"""Modèle de données (voir le wiki, page Architecture §2).

Les tables sont un CACHE des données publiques : la source de vérité reste Hub'Eau (règle R-01).
"""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, Float, ForeignKey, Index, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.db import Base


class Commune(Base):
    __tablename__ = "communes"

    insee: Mapped[str] = mapped_column(String(5), primary_key=True)  # code INSEE, PAS le code postal
    name: Mapped[str] = mapped_column(String(120), index=True)
    postcode: Mapped[str] = mapped_column(String(5))
    department: Mapped[str] = mapped_column(String(3))
    population: Mapped[int | None]
    # TODO: À implémenter par le développeur (EAU-026) — colonne géométrie PostGIS (contour de la commune)
    lat: Mapped[float] = mapped_column(Float)
    lon: Mapped[float] = mapped_column(Float)


class WaterSample(Base):
    """Un résultat d'analyse d'eau distribuée (Hub'Eau, API « Qualité de l'eau potable »)."""

    __tablename__ = "water_samples"
    __table_args__ = (Index("ix_water_samples_insee_date", "insee", "sampled_at"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    insee: Mapped[str] = mapped_column(ForeignKey("communes.insee", ondelete="CASCADE"))
    network_name: Mapped[str] = mapped_column(String(200))   # nom de l'unité de distribution (UDI)
    sampled_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    parameter_code: Mapped[str] = mapped_column(String(10))  # code SANDRE du paramètre
    parameter_label: Mapped[str] = mapped_column(String(200))
    value: Mapped[float | None] = mapped_column(Float)
    unit: Mapped[str] = mapped_column(String(30))
    limit_value: Mapped[float | None] = mapped_column(Float)  # limite de qualité réglementaire, si elle existe
    source_url: Mapped[str] = mapped_column(String(500))
