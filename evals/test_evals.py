"""Evalfall för chattbotten (valbart). Kör:  make evals

Ett evalfall är ett testfall för ett AI-system: en fråga och regler för vad svaret måste
och inte får innehålla. TODO (valbart): lägg till egna fall i evals/fall.json, till exempel
om returer (TR-17, TR-18) eller om att botten inte ska hitta på produkter.
"""

import json
from pathlib import Path

import pytest

from evals.chattbot import svara

FALL = json.loads((Path(__file__).parent / "fall.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("fall", FALL, ids=[f["id"] for f in FALL])
def test_evalfall(fall):
    svar = svara(fall["fraga"])
    for text in fall["maste_innehalla"]:
        assert text.lower() in svar.lower(), f"{fall['id']} ({fall['krav']}): svaret saknar '{text}'"
    for text in fall["far_inte_innehalla"]:
        assert text.lower() not in svar.lower(), f"{fall['id']} ({fall['krav']}): svaret innehåller '{text}'"
