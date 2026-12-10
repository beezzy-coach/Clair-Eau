from datetime import UTC, datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.models import Commune, WaterSample
from app.schemas import ParameterResult, WaterQuality
from app.services.quality import Result, explain, status, verdict

router = APIRouter()


@router.get("/{insee}/eau-potable", response_model=WaterQuality)
def drinking_water(insee: str, db: Session = Depends(get_db)):
    """Qualité de l'eau du robinet : résultats du dernier prélèvement et verdict en langage clair."""
    if db.get(Commune, insee) is None:
        raise HTTPException(status_code=404, detail="Commune inconnue")
    # TODO: À implémenter par le développeur (EAU-020) — avec USE_MOCK_DATA=false, rafraîchir le cache
    # depuis Hub'Eau (services/hubeau.py) si la dernière mise à jour a plus de 24 h.
    rows = db.scalars(
        select(WaterSample).where(WaterSample.insee == insee).order_by(WaterSample.sampled_at.desc())
    ).all()
    results = [Result(r.parameter_code, r.parameter_label, r.value, r.limit_value, r.sampled_at) for r in rows]
    v, text = verdict(results, datetime.now(UTC))
    last = rows[0].sampled_at if rows else None
    latest = [r for r in rows if r.sampled_at == last]
    params = [
        ParameterResult(code=r.parameter_code, label=r.parameter_label, value=r.value, unit=r.unit,
                        limit_value=r.limit_value, sampled_at=r.sampled_at,
                        status=status(Result(r.parameter_code, r.parameter_label, r.value, r.limit_value,
                                             r.sampled_at)),
                        explanation=explain(r.parameter_code, r.parameter_label))
        for r in latest
    ]
    return WaterQuality(insee=insee, network_name=rows[0].network_name if rows else None, last_sample=last,
                        verdict=v, verdict_text=text, parameters=params,
                        source="Données factices de démonstration" if rows and rows[0].source_url ==
                        "donnees-factices" else "Hub'Eau — ARS / ministère de la Santé")


@router.get("/{insee}/eau-potable/historique")
def history(insee: str, parameter: str):
    # TODO: À implémenter par le développeur (EAU-009) — [{ sampled_at, value }] sur 12 mois pour un paramètre
    raise HTTPException(status_code=501, detail="Pas encore implémenté (EAU-009)")
