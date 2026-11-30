"""Milstolpe lektion 6 – kontrolleras med:  make milstolpe L=6

Att jobbet i .github/workflows/prestanda-sakerhet.yml blir grönt ser du under Actions på GitHub.
"""

import json
import re

import pytest

from tests.milestones.hjalp import ROOT, own_words, section_words

pytestmark = [pytest.mark.milestone, pytest.mark.milestone_l6]

LOAD = ROOT / "perf" / "k6" / "load.js"
RESULT = ROOT / "perf" / "k6" / "resultat.json"
WORKFLOW = ROOT / ".github" / "workflows" / "prestanda-sakerhet.yml"


def _code(path):
    return "\n".join(line for line in path.read_text(encoding="utf-8").splitlines()
                     if not line.lstrip().startswith(("//", "#")))


def test_l6_budgeten_finns_som_thresholds():
    code = _code(LOAD).replace(" ", "")
    assert "thresholds" in code, "options i perf/k6/load.js saknar thresholds (TODO)."
    for expected in ("p(95)<500", "p(99)<1000", "rate<0.01"):
        assert expected in code, f"Budgeten '{expected}' saknas i thresholds."


def test_l6_lasttestet_ar_kort_mot_butiken():
    assert RESULT.exists(), "perf/k6/resultat.json saknas. Kör  make k6  (butiken måste vara igång)."
    metrics = json.loads(RESULT.read_text(encoding="utf-8"))["metrics"]
    duration = metrics["http_req_duration"]
    assert "p(95)" in duration and "thresholds" in duration, "Resultatet saknar p(95) eller thresholds. Kör om  make k6  efter att du lagt in budgeten."
    assert metrics["http_reqs"]["count"] >= 100, "Resultatet har för få anrop för att vara ett lasttest."


def test_l6_tolkningen_ar_skriven():
    words = own_words("perf/k6/tolkning.md")
    assert words >= 80, f"perf/k6/tolkning.md har {words} egna ord. Skriv minst 80: resultat mot budget, flaskhals och förslag."
    text = (ROOT / "perf" / "k6" / "tolkning.md").read_text(encoding="utf-8")
    assert re.search(r"\d+(,\d+)?\s*ms", text.split("## Budget och resultat", 1)[-1]), "Fyll i dina uppmätta värden (i ms) i tabellen."


def test_l6_k6_rok_i_ci():
    code = _code(WORKFLOW)
    assert "grafana/setup-k6-action@v1" in code and "k6 run" in code, "TODO 1 i prestanda-sakerhet.yml: k6-röktestet saknas."


def test_l6_zap_baslinje_i_ci():
    code = _code(WORKFLOW)
    assert "zaproxy/action-baseline@v0.15.0" in code, "TODO 2 i prestanda-sakerhet.yml: ZAP-baslinjeskanningen saknas."
    assert "127.0.0.1" in code or "localhost" in code, "ZAP ska skanna den lokala butiken i jobbet, inget annat."


def test_l6_teststrategin_om_prestanda_och_sakerhet():
    words = section_words(5)
    assert words >= 50, f"Avsnitt 5 (prestanda och säkerhet) i docs/teststrategi.md har {words} egna ord. Skriv minst 50, med tre ZAP-larm."
