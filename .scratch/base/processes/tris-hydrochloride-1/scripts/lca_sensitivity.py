"""Sensitivity of tris-hydrochloride-1's screening chain to the assumptions that drive it (DESIGN.md D-009).

Run with `cheme run scripts/lca_sensitivity.py` after `scripts/lca_chain.py` (and tris-1's `scripts/lca_sensitivity.py`).
It reads lca/screening/chain-contributions.csv (the contribution of each flow to the climate-change result of the
chain, kg CO2-eq per kg of salt) and the unrounded tris-1 values of tris-1's lca/screening/chain-sensitivity.csv, re-scales the
flows a driver touches and adds what a scenario adds; the model is linear in the flows, so the arithmetic is exact for
these scalings. Writes lca/screening/chain-sensitivity.md. The scalings are ASSUMED ranges, not data. Nothing here is an
output of `cheme assess lca --write`.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCR = ROOT / "lca" / "screening"
TRIS_SENS = ROOT.parent / "tris-1" / "lca" / "screening" / "chain-sensitivity.csv"
BASE: dict[str, float] = {}
QTY: dict[str, float] = {}
with (SCR / "chain-contributions.csv").open(encoding="utf-8") as fh:
    for row in csv.DictReader(fh):
        if row["scenario"] == "baseline" and row["category"] == "climate-change" and row["key"] != "total" and row["impact"]:
            BASE[row["key"]] = BASE.get(row["key"], 0.0) + float(row["impact"])
            QTY[row["key"]] = float(row["quantity"] or 0)


def tris_value(prefix: str) -> float:
    """tris-1's chain value (kg CO2-eq per kg of base, unrounded) of the scenario whose name starts with prefix."""
    with TRIS_SENS.open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            if row["scenario"].startswith(prefix):
                return float(row["kg_co2e_per_kg"])
    raise KeyError(prefix)


TRIS_BASE = BASE["feed:TRISF"] / QTY["feed:TRISF"]   # tris-1's chain per kg of base, as linked here
TRIS = {
    "nitromethane-1 foreground only (LOWER BOUND)": tris_value("nitromethane-1, foreground only"),
    "nitromethane-1 chained, mass allocation": tris_value("nitromethane-1 chained, mass allocation"),
    "nitromethane-1 chained, N2O x 3": tris_value("nitromethane-1 chained, N2O x 3"),
    "tris-1 best case": tris_value("best case"),
    "tris-1 worst case": tris_value("worst case"),
    "tris-1 steam heat-integrated": tris_value("LP steam, heat-integrated"),
}
with (ROOT / "lca" / "inventory.csv").open(encoding="utf-8") as fh:   # the ethanol is a gap: no row in the contributions
    ETOH_KG = next(float(r["quantity"]) for r in csv.DictReader(fh) if r["key"] == "feed:ETOHF")
CO2_EINC = 0.2132   # kg CO2 per kg of salt: ethanol losses to incineration (lca/lca.yaml ethanol-incineration)
# LP steam per kg of salt (D-007, D-011): the stream table's 4.75 kWh/kg (C-101 at 1.25 x Rmin, scripts/columns.py); C-101
# at 1.05 x Rmin 4.30 and at 1.5 x Rmin 5.33 (the reboiler duties scripts/columns.py prints); the pinch target at
# dTmin 10 K 4.23 (scripts/heat_integration.py)
STEAM_BASE, STEAM_RMIN, STEAM_HIGH, STEAM_PINCH = 4.755, 4.296, 5.329, 4.234
SEA = 0.015 * QTY["feed:TRISF"] / 1000 * 9000  # ASSUMED container ship 0.015 kg CO2e/tkm, 9000 km


def tris(v: float) -> dict[str, float]:
    return {"feed:TRISF": v / TRIS_BASE}


SCENARIOS = [
    ("base case (chain; tris-1 with its nitromethane placeholder)", {}, 0.0),
    *[(f"base: {k} ({v:.2f} per kg of base)", tris(v), 0.0) for k, v in TRIS.items()],
    ("base nitromethane-1 chained, plus the ethanol at an ASSUMED 1.0 kg CO2-eq/kg (a gap in the chain)", tris(TRIS["nitromethane-1 chained, mass allocation"]), 1.0 * ETOH_KG),
    ("base nitromethane-1 chained, plus the ethanol at an ASSUMED 2.0 kg CO2-eq/kg", tris(TRIS["nitromethane-1 chained, mass allocation"]), 2.0 * ETOH_KG),
    ("ethanol recovery as first built (99 %, no 5 % loss): make-up 3.8 g/kg, no ethanol incinerated", {"transport:inbound-road": 1 - (ETOH_KG - 0.0038) / (QTY["transport:inbound-road"] / 0.5)}, -CO2_EINC),
    ("plus the sea leg of the base from the US Gulf Coast (9000 km at an ASSUMED 0.015 kg CO2-eq/tkm)", {}, SEA),
    (f"LP steam, heat-integrated (the pinch target at dTmin 10 K: {STEAM_PINCH:.2f} instead of {STEAM_BASE:.2f} kWh/kg)", {"feed:LPS": STEAM_PINCH / STEAM_BASE}, 0.0),
    (f"LP steam with C-101 at 1.05 x Rmin ({STEAM_RMIN:.2f} kWh/kg, about 65 stages)", {"feed:LPS": STEAM_RMIN / STEAM_BASE}, 0.0),
    (f"LP steam with C-101 at 1.5 x Rmin ({STEAM_HIGH:.2f} kWh/kg)", {"feed:LPS": STEAM_HIGH / STEAM_BASE}, 0.0),
    ("without the GMP finishing area (sub-activity removed)", {"consumable:gmp-hvac-electricity": 0.0, "consumable:gmp-hvac-heat": 0.0}, 0.0),
    ("GMP finishing area x 3 (a larger or a grade C room)", {"consumable:gmp-hvac-electricity": 3.0, "consumable:gmp-hvac-heat": 3.0}, 0.0),
    ("hydrochloric acid x 2 (the chlorine chain is partial in the chain)", {"feed:HCLF": 2.0}, 0.0),
    ("grid electricity x 0 (renewable power, German site)", {"feed:POWER": 0.0, "consumable:gmp-hvac-electricity": 0.0, "product:CW": 0.0, "product:BRINE": 0.0}, 0.0),
    ("crystallisation yield 60 % per pass instead of 80 % (more recycle: steam x 1.4)", {"feed:LPS": 1.4}, 0.0),
]


def total(scale: dict[str, float], add: float) -> float:
    return sum(v * scale.get(k, 1.0) for k, v in BASE.items()) + add


def main() -> int:
    base = total({}, 0.0)
    lines = ["# Sensitivity of the screening chain of tris-hydrochloride-1 (scripts/lca_sensitivity.py)", "",
             "Not a library LCA output: arithmetic on lca/screening/chain-contributions.csv (scripts/lca_chain.py) and tris-1's "
             f"lca/screening/chain-sensitivity.csv (unrounded). Climate change, kg CO2-eq per kg of tris hydrochloride, cradle-to-gate; base case {base:.2f} "
             f"(partial: the gaps are listed in lca/screening/chain-results.md; the ethanol, {ETOH_KG:.3f} kg per kg, is one). Tris-1's chain "
             f"{TRIS_BASE:.2f} per kg of base as linked here. The scalings are ASSUMED ranges.", "",
             "| scenario | kg CO2-eq per kg | change |", "|---|---|---|"]
    for name, scale, add in SCENARIOS:
        t = total(scale, add)
        lines.append(f"| {name} | {t:.2f} | {100 * (t / base - 1):+.0f} % |")
    out = "\n".join(lines) + "\n"
    (SCR / "chain-sensitivity.md").write_text(out, encoding="utf-8", newline="\n")
    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
