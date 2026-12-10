"""Sensitivity of tris-1's screening chain to the assumptions that drive it (DESIGN.md D-012).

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

FEEDS = ["feed:FORMALIN", "feed:NMF", "feed:H2F"]
# nitromethane-1 (the reviewed library entry, branch feat/nitromethane-1, not yet on main): per kg of nitromethane,
# mass-allocated foreground screening, as the coordinator reported it (N2O 2.09, CO2 0.90, electricity 0.22); the Atlas
# build reads the dataset through lca/mappings.yaml, these numbers only scale the chain's placeholder line here
NM1 = {"mass allocation": 3.21, "energy allocation": 1.88, "N-mole allocation": 4.22, "N2O 0.15 %": 1.4, "N2O 3 %": 7.3}
PLACEHOLDER_PER_KG = BASE["feed:NMF"] / 0.645774  # the placeholder's kg CO2-eq per kg of nitromethane
SCENARIOS = [
    ("base case (chain)", {}),
    ("LP steam x 0.5 (heat integration or MVR on the columns, reflux 1.0)", {"feed:LPS": 0.5}),
    ("LP steam x 1.5 (no recovery of the feed exchangers, reflux 2.0)", {"feed:LPS": 1.5}),
    ("nitromethane placeholder x 0.5 (a better route than the 50 % placeholder)", {"feed:NMF": 0.5}),
    ("nitromethane placeholder x 2 (a poorer route)", {"feed:NMF": 2.0}),
    ("nitromethane placeholder x 4", {"feed:NMF": 4.0}),
    ("yield on nitromethane 90 % instead of 78 % (mother-liquor purge 2 % instead of 6 %): the three feeds x 0.867", {k: 0.867 for k in FEEDS}),
    ("formalin x 1.5 (the methanol's reforming CO2 is missing in the chain)", {"feed:FORMALIN": 1.5}),
    ("hydrogen x 0.1 (green hydrogen)", {"feed:H2F": 0.1}),
    ("grid electricity x 0 (renewable power: power, cooling water and brine)", {"feed:POWER": 0.0, "product:CW": 0.0, "product:BRINE": 0.0}),
    *[(f"nitromethane-1 instead of the placeholder, {k} ({v} kg CO2-eq per kg of nitromethane)", {"feed:NMF": v / PLACEHOLDER_PER_KG}) for k, v in NM1.items()],
    ("steam x 0.5, nitromethane x 0.5, yield 90 %", {"feed:LPS": 0.5, "feed:NMF": 0.5 * 0.867, "feed:FORMALIN": 0.867, "feed:H2F": 0.867}),
    ("steam x 1.5, nitromethane x 4, yield 78 %", {"feed:LPS": 1.5, "feed:NMF": 4.0}),
]


def total(scale: dict[str, float]) -> float:
    return sum(v * scale.get(k, 1.0) for k, v in BASE.items())


def main() -> int:
    base = total({})
    lines = ["# Sensitivity of the screening chain of tris-1 (scripts/lca_sensitivity.py)", "",
             f"Climate change, kg CO2-eq per kg of tris base, cradle-to-gate; base case {base:.2f} (partial: gaps listed in lca/chain-results.md). "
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
