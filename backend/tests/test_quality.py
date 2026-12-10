from datetime import datetime

import pytest

from app.services.quality import Result, trend, verdict

T = datetime(2026, 11, 2)


def test_verdict_uses_only_latest_sample():
    old_bad = Result("1340", "Nitrates", 62.0, 50.0, datetime(2026, 6, 1))
    new_ok = Result("1340", "Nitrates", 30.0, 50.0, T)
    assert verdict([old_bad, new_ok], datetime(2026, 12, 1))[0] == "bonne"


@pytest.mark.skip(reason="EAU-006 : à implémenter")
def test_verdict_a_surveiller_above_vigilance_ratio():
    assert verdict([Result("1340", "Nitrates", 45.0, 50.0, T)], datetime(2026, 12, 1))[0] == "a_surveiller"


@pytest.mark.skip(reason="EAU-010 : à implémenter")
def test_trend_rising():
    values = [(datetime(2026, m, 1), 20.0 + 2 * m) for m in range(1, 12)]
    assert trend(values) == "hausse"
