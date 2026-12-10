"""Données de démo : 8 communes et 12 mois d'analyses d'eau FACTICES (une par mois).

    python -m app.seed

Idempotent : on peut le relancer sans créer de doublons (tout est recréé à neuf).
"""

from __future__ import annotations

import random
from datetime import UTC, datetime, timedelta

from sqlalchemy import delete

from app.core.db import SessionLocal
from app.mock_data import COMMUNES, PARAMETERS
from app.models import Commune, WaterSample

MONTHS = 12


def run() -> None:
    rng = random.Random(42)
    today = datetime.now(UTC).replace(hour=9, minute=30, second=0, microsecond=0)
    with SessionLocal() as db:
        db.execute(delete(WaterSample))
        db.execute(delete(Commune))
        count = 0
        for insee, name, postcode, dep, pop, lat, lon in COMMUNES:
            db.add(Commune(insee=insee, name=name, postcode=postcode, department=dep, population=pop,
                           lat=lat, lon=lon))
            for month in range(MONTHS):
                sampled_at = today - timedelta(days=30 * month + rng.randint(0, 5))
                for code, label, unit, limit, by_commune, default in PARAMETERS:
                    base = by_commune.get(insee, default)
                    value = round(max(0.0, base * rng.uniform(0.85, 1.15)), 2)
                    # Châteaudun : nitrates en hausse, un dépassement il y a 4 mois (ticket EAU-010)
                    if insee == "28088" and code == "1340":
                        value = round(base - month * 0.8 + (8 if month == 4 else 0), 1)
                    db.add(WaterSample(insee=insee, network_name=f"Réseau de {name}", sampled_at=sampled_at,
                                       parameter_code=code, parameter_label=label, value=value, unit=unit,
                                       limit_value=limit, source_url="donnees-factices"))
                    count += 1
        db.commit()
    print(f"Seed OK : {len(COMMUNES)} communes, {count} résultats d'analyse factices sur {MONTHS} mois")


if __name__ == "__main__":
    run()
