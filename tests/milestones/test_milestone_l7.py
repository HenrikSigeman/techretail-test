"""Milstolpe lektion 7 – kontrolleras med:  make milstolpe L=7   (butiken måste vara igång)

Kontrollen kör Eriks test 20 gånger och tar därför ungefär en halv minut.
"""

import csv
import re

import pytest

from tests.milestones.hjalp import ROOT, fixed_waits, own_words, run_pytest, summary

pytestmark = [pytest.mark.milestone, pytest.mark.milestone_l7]

ERIK = ROOT / "felsokning" / "instabila" / "test_erik_kundvagn.py"
CATEGORIES = {"Produktfel", "Testfel", "Miljöfel", "Instabilt test"}


def test_l7_eriks_test_utan_fast_vantetid():
    lines = fixed_waits(ERIK)
    assert not lines, f"Eriks test har fortfarande en fast väntetid på rad {lines}. Vänta på tillståndet med expect i stället."
    assert "expect(" in ERIK.read_text(encoding="utf-8"), "Använd expect(...) så att Playwright väntar automatiskt."


def test_l7_eriks_test_ar_stabilt_20_av_20():
    result = run_pytest(str(ERIK), "--count", "20", "-q")
    assert result.returncode == 0 and "20 passed" in result.stdout, (
        "Eriks test ska bli grönt 20 av 20 gånger.\n" + summary(result))


def test_l7_tio_ci_fel_klassade():
    rows = list(csv.DictReader((ROOT / "felsokning" / "ci-feldataset" / "urval-10.csv").open(encoding="utf-8")))
    unclassified = [r["fel_id"] for r in rows if r["min_kategori"].strip() not in CATEGORIES]
    assert not unclassified, f"Klassa felen {', '.join(unclassified)} med en av: {', '.join(sorted(CATEGORIES))}."
    no_reason = [r["fel_id"] for r in rows if len(r["motivering"].split()) < 3]
    assert not no_reason, f"Skriv en motivering (minst tre ord) för {', '.join(no_reason)}."


def test_l7_felsokningsrapporten():
    words = own_words("docs/felsokning.md")
    assert words >= 150, f"docs/felsokning.md har {words} egna ord. Skriv minst 150."
    text = (ROOT / "docs" / "felsokning.md").read_text(encoding="utf-8")
    section = text.split("## 2.", 1)[-1]
    assert re.search(r"\d+\s*%", section), "Skriv in träffsäkerheten (i procent) under avsnitt 2."
    assert re.search(r"20 (av|/) ?20", text), "Visa beviset för Eriks test: 20 av 20 gröna."
