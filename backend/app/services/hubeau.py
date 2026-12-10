"""Construction des requêtes et lecture des réponses Hub'Eau (fonctions pures, testables sans réseau).

Documentation : https://hubeau.eaufrance.fr/page/api-qualite-eau-potable
Voir aussi le wiki, page « Données publiques ».
"""

from __future__ import annotations

from datetime import datetime
from urllib.parse import urlencode

from app.services.quality import Result

DRINKING_WATER_PATH = "/v1/qualite_eau_potable/resultats_dis"


def drinking_water_url(base_url: str, insee: str, size: int = 200) -> str:
    """URL des derniers résultats d'analyse d'eau distribuée pour une commune.

    >>> drinking_water_url("https://hubeau.eaufrance.fr/api", "35238", 50)
    'https://hubeau.eaufrance.fr/api/v1/qualite_eau_potable/resultats_dis?code_commune=35238&size=50&sort=desc'
    """
    return f"{base_url}{DRINKING_WATER_PATH}?" + urlencode({"code_commune": insee, "size": size, "sort": "desc"})


def parse_results(payload: dict) -> list[Result]:
    """Transforme la réponse JSON de Hub'Eau en résultats.

    >>> parse_results({"data": [{"code_parametre": "1340", "libelle_parametre": "Nitrates (en NO3)",
    ...   "resultat_numerique": 18.0, "limite_qualite_parametre": "<=50 mg/L",
    ...   "date_prelevement": "2026-11-02T09:30:00Z"}]})[0].limit_value
    50.0
    """
    out = []
    for row in payload.get("data", []):
        out.append(Result(
            code=str(row["code_parametre"]),
            label=row["libelle_parametre"],
            value=row.get("resultat_numerique"),
            limit_value=parse_limit(row.get("limite_qualite_parametre")),
            sampled_at=datetime.fromisoformat(row["date_prelevement"].replace("Z", "+00:00")),
        ))
    return out


def parse_limit(text: str | None) -> float | None:
    """Extrait la valeur numérique d'une limite au format Hub'Eau.

    >>> parse_limit("<=50 mg/L"), parse_limit("<=0,1 µg/L"), parse_limit(None)
    (50.0, 0.1, None)
    """
    if not text:
        return None
    # TODO: À implémenter par le développeur (EAU-013) — gérer les limites du type « >=6,5 et <=9 » (pH)
    number = "".join(c for c in text.split()[0] if c.isdigit() or c in ",.").replace(",", ".")
    return float(number) if number else None
