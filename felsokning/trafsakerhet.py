"""Räkna träffsäkerheten för din klassning av CI-fel (lektion 7).

    make trafsakerhet
    uv run python felsokning/trafsakerhet.py <min_klassning.csv> <facit.csv>

Träffsäkerhet = antal rätt klassade fel / antal klassade fel.
Standard: felsokning/ci-feldataset/urval-10.csv mot urval-10-facit.csv.
Giltiga kategorier: Produktfel, Testfel, Miljöfel, Instabilt test.
"""

import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent / "ci-feldataset"
CATEGORIES = {"Produktfel", "Testfel", "Miljöfel", "Instabilt test"}


def main(argv: list[str]) -> int:
    mine_file = Path(argv[0]) if argv else HERE / "urval-10.csv"
    facit_file = Path(argv[1]) if len(argv) > 1 else HERE / "urval-10-facit.csv"
    mine = {r["fel_id"]: r for r in csv.DictReader(mine_file.open(encoding="utf-8"))}
    facit = {r["fel_id"]: r for r in csv.DictReader(facit_file.open(encoding="utf-8"))}
    missing = [i for i, r in mine.items() if r.get("min_kategori", "").strip() not in CATEGORIES]
    if missing:
        print(f"Ej klassade eller ogiltig kategori: {', '.join(missing)}")
        print(f"Giltiga kategorier: {', '.join(sorted(CATEGORIES))}")
        return 1
    right = 0
    for fid, row in mine.items():
        truth = facit[fid]["kategori"]
        ok = row["min_kategori"].strip() == truth
        right += ok
        mark = "rätt" if ok else f"fel – facit: {truth} ({facit[fid].get('rotorsak', '')})"
        print(f"  {fid}  {row['min_kategori']:15s} {mark}")
    print(f"\nTräffsäkerhet: {right} av {len(mine)} = {right / len(mine):.0%}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
