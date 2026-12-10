"""Restrictions d'eau en période de sécheresse (VigiEau). Voir le wiki, page « Données publiques »."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.db import get_db
from app.mock_data import RESTRICTIONS
from app.models import Commune
from app.schemas import Restriction

router = APIRouter()

LABELS = {
    "aucune": "Pas de restriction en cours",
    "vigilance": "Vigilance : économisez l'eau",
    "alerte": "Alerte : arrosage et lavage de voiture limités",
    "alerte_renforcee": "Alerte renforcée : usages non prioritaires fortement limités",
    "crise": "Crise : seuls les usages prioritaires (santé, sécurité, eau potable) sont autorisés",
}


@router.get("/{insee}/restrictions", response_model=Restriction)
def restrictions(insee: str, db: Session = Depends(get_db)):
    commune = db.get(Commune, insee)
    if commune is None:
        raise HTTPException(status_code=404, detail="Commune inconnue")
    if not settings.use_mock_data:
        # TODO: À implémenter par le développeur (EAU-024) — appeler VigiEau avec les coordonnées de la commune
        raise HTTPException(status_code=501, detail="Pas encore implémenté (EAU-024)")
    level = RESTRICTIONS.get(commune.department, "aucune")
    return Restriction(insee=insee, level=level, label=LABELS[level], mock=True)
