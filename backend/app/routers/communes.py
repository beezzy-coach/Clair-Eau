from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.models import Commune
from app.schemas import CommuneOut

router = APIRouter()


@router.get("", response_model=list[CommuneOut])
def search(q: str = Query(..., min_length=2, description="Début du nom de la commune"), db: Session = Depends(get_db)):
    """Recherche de communes par nom (insensible à la casse)."""
    # TODO: À implémenter par le développeur (EAU-002) — ignorer les accents et les tirets (« chateaudun »)
    # TODO: À implémenter par le développeur (EAU-012) — avec USE_MOCK_DATA=false, interroger geo.api.gouv.fr
    stmt = select(Commune).where(func.lower(Commune.name).startswith(q.lower())).order_by(
        Commune.population.desc()).limit(10)
    return db.scalars(stmt).all()


@router.get("/{insee}", response_model=CommuneOut)
def get_commune(insee: str, db: Session = Depends(get_db)):
    commune = db.get(Commune, insee)
    if commune is None:
        raise HTTPException(status_code=404, detail="Commune inconnue")
    return commune
