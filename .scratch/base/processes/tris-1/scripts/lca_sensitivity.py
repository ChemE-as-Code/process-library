"""Sensitivity of tris-1's screening chain to the assumptions that drive it (DESIGN.md D-012).

Run with `cheme run scripts/lca_sensitivity.py` after `scripts/lca_chain.py`. It reads
lca/screening/chain-contributions.csv (the contribution of each flow to the climate-change result of the chain, kg CO2-eq
per kg of tris) and lca/screening/chain-probes.csv (the chain's factors per kg of nitric-acid-1's acid and of
methanol-1's methanol), re-scales the flows a driver touches and adds what a scenario adds; the model is linear in the
flows, so the arithmetic is exact for these scalings. Writes lca/screening/chain-sensitivity.md. The scalings are
ASSUMED ranges, not data: they show which assumption moves the result. Nothing here is an output of
`cheme assess lca --write`.
"""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCR = ROOT / "lca" / "screening"
BASE: dict[str, float] = {}
QTY: dict[str, float] = {}
with (SCR / "chain-contributions.csv").open(encoding="utf-8") as fh:
    for row in csv.DictReader(fh):
        if row["scenario"] == "baseline" and row["category"] == "climate-change" and row["key"] != "total" and row["impact"]:
            BASE[row["key"]] = BASE.get(row["key"], 0.0) + float(row["impact"])
            QTY[row["key"]] = float(row["quantity"] or 0)
PROBE: dict[str, float] = {}
with (SCR / "chain-probes.csv").open(encoding="utf-8") as fh:
    for row in csv.DictReader(fh):
        PROBE[row["dataset"]] = float(row["kg_co2e_per_kg"])

STEAM = "feed:LPS"
# LP steam per kg of tris (D-010, D-015): the stream table's 7.38 kWh/kg (columns at 1.25 x Rmin, scripts/columns.py);
# the columns at 1.05 x Rmin 6.96 and at 1.5 x Rmin 7.91 (the reboiler duties scripts/columns.py prints); the pinch
# target at dTmin 10 K 6.20 (scripts/heat_integration.py)
STEAM_BASE, STEAM_RMIN, STEAM_HIGH, STEAM_PINCH = 7.381, 6.959, 7.909, 6.196
FEEDS = ["feed:FORMALIN", "feed:NMF", "feed:H2F"]
GRID = ["feed:POWER", "product:CW", "product:CHW", "product:BRINE", "consumable:gmp-hvac-electricity"]
NM_KG = QTY["feed:NMF"]                       # kg of nitromethane per kg of tris
PLACEHOLDER = BASE["feed:NMF"] / NM_KG        # the placeholder's kg CO2-eq per kg of nitromethane
EF_MEOH = PROBE["methanol-1"]
EF_ACID = PROBE["nitric-acid-1"]
EF_H2 = BASE["feed:H2F"] / QTY["feed:H2F"]
# direct CO2 of the two incineration estimates, kg per kg of tris (lca/lca.yaml emission_estimates):
# purge 0.2382 kg x 0.5889, methanol losses 0.2546 kg x 1.3526
CO2_PURGE, CO2_MLINC = 0.1403, 0.3443

# nitromethane-1 (the reviewed entry, branch feat/nitromethane-1, not yet on main), per kg of nitromethane, mass
# allocation (20.8 %): foreground only 3.207 (N2O 2.085, CO2 0.898, electricity 0.224); its inputs that are gaps there,
# per kg of nitromethane: nitric acid 60 wt% 1.5605 kg, propane 0.7934 kg, LP steam 2.4646 kWh, process water 0.4920 kg,
# cooling water 6.792 kWh, wastewater 1.6787 kg; chained here with this chain's factors (propane as natural gas
# upstream only, ASSUMED: its carbon leaving as CO2 is already in the 0.898)
NM1_FOREGROUND = 3.207
NM1_WATER = 0.4920 * 0.0001913 + 6.792 * 0.003364 + 1.6787 * 0.00017088   # process water, cooling water, wastewater
NM1_CHAINED = NM1_FOREGROUND + 1.5605 * EF_ACID + 0.7934 * 0.4658 + 2.4646 * 0.2361 + NM1_WATER
NM1_ARITH = (f"{NM1_FOREGROUND} + 1.5605 kg acid x {EF_ACID:.3f} + 0.7934 kg propane x 0.4658 + 2.4646 kWh steam x 0.2361 "
             f"+ water, cooling water and wastewater {NM1_WATER:.3f} = {NM1_CHAINED:.2f}")
# FORMRED at the pin (cheme process reactors, step R201): extent 0.7614 kmol/h on 252.526 kg/h of product (S40), i.e.
# per kg of tris 0.0905 kg of formaldehyde (30.026 kg/kmol) and 0.0061 kg of hydrogen (2.016) to 0.0966 kg of methanol
# (32.042) (D-004, D-006)
FORMRED_EXTENT, PRODUCT = 0.7614, 252.526
FORMRED_CH2O = FORMRED_EXTENT * 30.026 / PRODUCT
FORMRED_H2 = FORMRED_EXTENT * 2.016 / PRODUCT
FORMRED_MEOH = FORMRED_EXTENT * 32.042 / PRODUCT
FORMRED_OFF = FORMRED_MEOH * EF_MEOH - FORMRED_H2 * EF_H2 + FORMRED_CH2O * 44.01 / 30.026   # its carbon to CO2


def total(scale: dict[str, float], add: float = 0.0) -> float:
    return sum(v * scale.get(k, 1.0) for k, v in BASE.items()) + add


def nm(v: float) -> dict[str, float]:
    return {"feed:NMF": v / PLACEHOLDER}


SCENARIOS = [
    ("base case (chain; the columns simulated at 1.25 x Rmin, the nitromethane placeholder)", {}, 0.0),
    (f"LP steam, heat-integrated (the pinch target at dTmin 10 K: {STEAM_PINCH:.2f} instead of {STEAM_BASE:.2f} kWh/kg)", {STEAM: STEAM_PINCH / STEAM_BASE}, 0.0),
    (f"LP steam with the columns at 1.05 x Rmin ({STEAM_RMIN:.2f} kWh/kg, the least reflux a column of about 20 stages runs at)", {STEAM: STEAM_RMIN / STEAM_BASE}, 0.0),
    (f"LP steam with the columns at 1.5 x Rmin ({STEAM_HIGH:.2f} kWh/kg)", {STEAM: STEAM_HIGH / STEAM_BASE}, 0.0),
    ("solvent recovery as first built (98.5 % and 99.5 %, no 5 % loss): no make-up, no methanol incinerated; methanol-neutral, so no by-product to allocate",
     {"feed:MUF": 0.0, "transport:inbound-road": 1 - 0.508 / 2.995}, -CO2_MLINC),
    (f"FORMRED does not run: the excess formaldehyde survives (formals) to the purges and effluent: +{FORMRED_MEOH:.3f} kg methanol make-up, -{FORMRED_H2:.3f} kg hydrogen, its carbon to CO2",
     {}, FORMRED_OFF),
    ("yield on nitromethane 78 % instead of 87 % (the first build's purge-limited loop): the three feeds x 1.115", {k: 1.115 for k in FEEDS}, 0.0),
    ("yield on nitromethane 90 %: the three feeds x 0.967", {k: 0.967 for k in FEEDS}, 0.0),
    ("hydrogen x 0.1 (green hydrogen)", {"feed:H2F": 0.1}, 0.0),
    ("grid electricity x 0 (renewable power: power, cooling, chilled water, brine, GMP area)", {k: 0.0 for k in GRID}, 0.0),
    ("transport x 2 (1000 km)", {"transport:inbound-road": 2.0}, 0.0),
    ("without the GMP finishing sub-activity", {"consumable:gmp-hvac-electricity": 0.0, "consumable:gmp-hvac-heat": 0.0}, 0.0),
    ("nitromethane placeholder x 0.5", {"feed:NMF": 0.5}, 0.0),
    ("nitromethane placeholder x 2", {"feed:NMF": 2.0}, 0.0),
    (f"nitromethane-1, foreground only, mass allocation ({NM1_FOREGROUND} per kg NM): a LOWER BOUND", nm(NM1_FOREGROUND), 0.0),
    (f"nitromethane-1 chained, mass allocation ({NM1_CHAINED:.2f} per kg NM: {NM1_ARITH})", nm(NM1_CHAINED), 0.0),
    ("nitromethane-1 chained, energy allocation (x 12.2/20.8)", nm(NM1_CHAINED * 12.2 / 20.8), 0.0),
    ("nitromethane-1 chained, N-mole shares (x 27.3/20.8)", nm(NM1_CHAINED * 27.3 / 20.8), 0.0),
    ("nitromethane-1 chained, N2O x 3 (its ASSUMED N2O, 2.085 of the 3.207)", nm(NM1_CHAINED + 2 * 2.085), 0.0),
    ("nitromethane-1 chained, N2O abated by 90 %", nm(NM1_CHAINED - 0.9 * 2.085), 0.0),
    ("best case: steam heat-integrated, nitromethane-1 chained with N2O abated by 90 %, yield 90 %, recovery as first built",
     {STEAM: STEAM_PINCH / STEAM_BASE, "feed:NMF": (NM1_CHAINED - 0.9 * 2.085) / PLACEHOLDER * 0.967, "feed:FORMALIN": 0.967, "feed:H2F": 0.967, "feed:MUF": 0.0}, -CO2_MLINC),
    ("worst case: steam with the columns at 1.5 x Rmin, nitromethane-1 chained with N2O x 3, yield 78 %, FORMRED does not run",
     {STEAM: STEAM_HIGH / STEAM_BASE, "feed:NMF": (NM1_CHAINED + 2 * 2.085) / PLACEHOLDER * 1.115, "feed:FORMALIN": 1.115, "feed:H2F": 1.115},
     FORMRED_OFF),
]


def main() -> int:
    base = total({})
    lines = ["# Sensitivity of the screening chain of tris-1 (scripts/lca_sensitivity.py)", "",
             "Not a library LCA output: arithmetic on lca/screening/chain-contributions.csv (scripts/lca_chain.py). "
             f"Climate change, kg CO2-eq per kg of tris base, cradle-to-gate; base case {base:.2f} (partial: the gaps are listed in "
             "lca/screening/chain-results.md). The scalings are ASSUMED ranges. Chain factors used: methanol-1 "
             f"{EF_MEOH:.3f} per kg, nitric-acid-1 (60 wt%) {EF_ACID:.3f} per kg, hydrogen-1 {EF_H2:.2f} per kg; the placeholder "
             f"nitromethane {PLACEHOLDER:.2f} per kg; {NM_KG:.4f} kg of nitromethane per kg of tris.", "",
             "| scenario | kg CO2-eq per kg | change |", "|---|---|---|"]
    rows = ["scenario,kg_co2e_per_kg"]
    for name, scale, add in SCENARIOS:
        t = total(scale, add)
        lines.append(f"| {name} | {t:.2f} | {100 * (t / base - 1):+.0f} % |")
        rows.append(f'"{name}",{t:.5f}')
    out = "\n".join(lines) + "\n"
    (SCR / "chain-sensitivity.md").write_text(out, encoding="utf-8", newline="\n")
    # the unrounded values, which tris-hydrochloride-1's scripts/lca_sensitivity.py reads (the table shows two decimals)
    (SCR / "chain-sensitivity.csv").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
