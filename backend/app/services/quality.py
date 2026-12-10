"""Lecture des analyses d'eau en langage clair. Aucune dépendance à la base ni à FastAPI.

Règles du cahier des charges (wiki, page Cahier des charges §4) :
- R-02 : un paramètre est « non conforme » si sa valeur dépasse la limite de qualité réglementaire.
- R-03 : verdict d'une commune = « non conforme » si au moins un paramètre l'est lors du dernier prélèvement,
  « à surveiller » si un paramètre dépasse VIGILANCE_RATIO × sa limite, « bonne » sinon.
- R-04 : au-delà de MAX_AGE_DAYS sans prélèvement, le verdict est « inconnue ».
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime, timedelta

VIGILANCE_RATIO = 0.75
MAX_AGE_DAYS = 365

# Explications en langage clair des paramètres les plus fréquents (code SANDRE → texte)
EXPLANATIONS = {
    "1340": "Les nitrates viennent surtout des engrais agricoles. Au-delà de 50 mg/L, l'eau est déconseillée "
            "aux femmes enceintes et aux nourrissons.",
    "1506": "Le chlore libre est ajouté volontairement pour désinfecter l'eau. Un léger goût est normal.",
    "1449": "Escherichia coli est une bactérie d'origine fécale : sa présence indique une contamination récente.",
    "1382": "Le plomb provient des anciennes canalisations. Laissez couler l'eau avant de la boire le matin.",
    "6276": "Total des pesticides détectés. La limite de 0,5 µg/L est une limite de précaution, très basse.",
    "1345": "La dureté (titre hydrotimétrique) mesure le calcaire. Elle n'a pas d'effet sur la santé.",
    "1302": "Le pH mesure l'acidité. Une eau trop acide peut corroder les canalisations.",
}


@dataclass(frozen=True)
class Result:
    code: str
    label: str
    value: float | None
    limit_value: float | None
    sampled_at: datetime


def status(result: Result) -> str:
    """Statut d'un résultat (règle R-02).

    >>> from datetime import datetime
    >>> t = datetime(2026, 11, 2)
    >>> status(Result("1340", "Nitrates", 62.0, 50.0, t))
    'non_conforme'
    >>> status(Result("1340", "Nitrates", 12.0, 50.0, t))
    'conforme'
    >>> status(Result("1345", "Dureté", 28.0, None, t))
    'sans_limite'
    """
    if result.limit_value is None or result.value is None:
        return "sans_limite"
    return "non_conforme" if result.value > result.limit_value else "conforme"


def explain(code: str, label: str) -> str:
    """Explication en langage clair d'un paramètre.

    >>> explain("1506", "Chlore libre")[:25]
    'Le chlore libre est ajout'
    """
    # TODO: À implémenter par le développeur (EAU-004) — au lieu d'un texte générique, proposer un lien
    # vers la page « Comprendre les analyses » et journaliser les codes inconnus pour compléter EXPLANATIONS.
    return EXPLANATIONS.get(code, f"{label} : paramètre suivi par l'Agence régionale de santé.")


def verdict(results: Sequence[Result], today: datetime) -> tuple[str, str]:
    """Verdict global sur les résultats du DERNIER prélèvement (règles R-03 et R-04).

    >>> from datetime import datetime
    >>> t = datetime(2026, 11, 2)
    >>> verdict([Result("1340", "Nitrates", 12.0, 50.0, t)], datetime(2026, 12, 1))[0]
    'bonne'
    >>> verdict([Result("1340", "Nitrates", 62.0, 50.0, t)], datetime(2026, 12, 1))[0]
    'non_conforme'
    >>> verdict([], datetime(2026, 12, 1))[0]
    'inconnue'
    """
    if not results:
        return "inconnue", "Aucune analyse disponible pour cette commune."
    last = max(r.sampled_at for r in results)
    if today - last > timedelta(days=MAX_AGE_DAYS):
        return "inconnue", "La dernière analyse a plus d'un an : la situation actuelle n'est pas connue."
    latest = [r for r in results if r.sampled_at == last]
    bad = [r.label for r in latest if status(r) == "non_conforme"]
    if bad:
        text = f"Dernière analyse non conforme : {', '.join(bad)}. Suivez les consignes de votre mairie."
        return "non_conforme", text
    # TODO: À implémenter par le développeur (EAU-006) — verdict « à surveiller » (règle R-03, VIGILANCE_RATIO)
    return "bonne", "L'eau respecte toutes les limites de qualité lors de la dernière analyse."


def trend(values: Sequence[tuple[datetime, float]]) -> str:
    """Tendance d'un paramètre sur 12 mois : « hausse », « baisse » ou « stable »."""
    # TODO: À implémenter par le développeur (EAU-010) — régression linéaire simple, sans numpy ;
    # seuil de pente documenté dans le Cahier des charges.
    raise NotImplementedError("EAU-010")
