"""Sensitivity of tris-hydrochloride-1's screening chain to the assumptions that drive it (DESIGN.md D-009).

Run with `cheme run scripts/lca_sensitivity.py` after `scripts/lca_chain.py`. It reads lca/chain-contributions.csv (the
contribution of each flow to the climate-change result of the chain, kg CO2-eq per kg of tris) and re-scales the flows
a driver touches; the model is linear in the flows, so the arithmetic is exact for these scalings. Writes
lca/chain-sensitivity.md. The scalings are ASSUMED ranges, not data: they show which assumption moves the result.
"""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = {}
with (ROOT / "lca" / "chain-contributions.csv").open(encoding="utf-8") as fh:
    for row in csv.DictReader(fh):
        if row["key"] != "total":
            BASE[row["key"]] = float(row["impact"])

# tris-1's chain per kg of base (6.10) with its nitromethane placeholder (2.09 per kg of nitromethane, 0.646 kg per kg of
# base) replaced by nitromethane-1 (reviewed library entry, not yet on main; per kg of nitromethane, mass-allocated
# foreground screening as the coordinator reported it): the base's factor scales by (6.10 - 1.35 + 0.646 x v) / 6.10
BASE_CHAIN, NM_PLACEHOLDER = 6.097, 0.646 * 2.086
NM1 = {"mass allocation": 3.21, "energy allocation": 1.88, "N-mole allocation": 4.22, "N2O 0.15 %": 1.4, "N2O 3 %": 7.3}
SCENARIOS = [
    ("base case (chain)", {}),
    ("tris base x 0.63 (tris-1 at its best case: steam x 0.5, nitromethane x 0.5, yield 90 %)", {"feed:TRISF": 0.63}),
    ("tris base x 1.86 (tris-1 at its worst case: steam x 1.5, nitromethane x 4)", {"feed:TRISF": 1.86}),
    ("tris base x 0.8 (tris-1 with its steam x 0.5 only, -20 %)", {"feed:TRISF": 0.8}),
    *[(f"base with nitromethane-1, {k} ({v} kg CO2-eq per kg of nitromethane)", {"feed:TRISF": (BASE_CHAIN - NM_PLACEHOLDER + 0.646 * v) / BASE_CHAIN}) for k, v in NM1.items()],
    ("LP steam x 0.5 (heat recovery, MVR on E-101, reflux 1.0)", {"feed:LPS": 0.5}),
    ("LP steam x 1.5", {"feed:LPS": 1.5}),
    ("without the GMP finishing area (sub-activity removed)", {"consumable:gmp-hvac-electricity": 0.0, "consumable:gmp-hvac-heat": 0.0}),
    ("GMP finishing area x 3 (a larger or a grade C room)", {"consumable:gmp-hvac-electricity": 3.0, "consumable:gmp-hvac-heat": 3.0}),
    ("hydrochloric acid x 2 (the chlorine chain is partial in the chain)", {"feed:HCLF": 2.0}),
    ("grid electricity x 0 (renewable power, German site)", {"feed:POWER": 0.0, "consumable:gmp-hvac-electricity": 0.0, "product:CW": 0.0, "product:BRINE": 0.0}),
    ("crystallisation yield 60 % per pass instead of 80 % (more recycle: steam x 1.4)", {"feed:LPS": 1.4}),
]


def total(scale: dict[str, float]) -> float:
    return sum(v * scale.get(k, 1.0) for k, v in BASE.items())


def main() -> int:
    base = total({})
    lines = ["# Sensitivity of the screening chain of tris-hydrochloride-1 (scripts/lca_sensitivity.py)", "",
             f"Climate change, kg CO2-eq per kg of tris hydrochloride, cradle-to-gate; base case {base:.2f} (partial: gaps listed in lca/chain-results.md). "
             "The scalings are ASSUMED ranges.", "", "| scenario | kg CO2-eq per kg | change |", "|---|---|---|"]
    for name, scale in SCENARIOS:
        t = total(scale)
        lines.append(f"| {name} | {t:.2f} | {100 * (t / base - 1):+.0f} % |")
    out = "\n".join(lines) + "\n"
    (ROOT / "lca" / "chain-sensitivity.md").write_text(out, encoding="utf-8")
    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
