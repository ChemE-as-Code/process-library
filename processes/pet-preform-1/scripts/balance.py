"""Electricity, water, gas and heat checks of the preform plant (DESIGN.md D-004 to D-008).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml. This script
gives what core has no model for and checks the result:

- the audited site's electricity, gas and water per preform and per kg (SRC-1), and the split of the
  electricity over P1 to P3 (D-005), which it hands to the flowsheet;
- the reject recycle solved by hand, beside core's solution (D-004);
- the least heat that drying and melting need, against the audited energy (D-008);
- the evaporation the cooling tower's share implies, against the energy that enters the site (D-006);
- the sensitivity to the preform weight and to the reject and purge shares (D-008).

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the library's
ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent

# SRC-1: US DOE assessment MU0063 (2025), plastic preforms
UNITS = 2.5e9  # preforms a year
KWH = 52_245_830.0
MMBTU = 15_526.0
TGAL = 23_368.0  # thousand US gallons bought
MJ_PER_MMBTU = 1055.056
L_PER_GAL = 3.785411784
HHV_CH4, LHV_CH4 = 55.49, 50.01  # MJ/kg, chemicals/chemicals.yaml

WEIGHT = 0.0235  # kg per preform (SRC-2); that the audited plant's weigh the same is ASSUMED
RATE = 8000.0  # kg/h of preforms, ASSUMED (D-002)

# material balance (D-003, D-004)
MOISTURE = 0.0025  # of the chips as delivered (SRC-3)
RESIDUAL = 20e-6  # after drying (SRC-6)
REJECT = 0.04  # of the melt (SRC-4)
PURGE = 0.10  # of the rejects, ASSUMED
FINES = 0.001  # of the chips, ASSUMED

# electricity split (D-005), kWh per kg melted (SRC-6)
EL_DRY, EL_MELT = 0.55 - 0.26, 0.26

# enthalpies (D-008)
CP_SOLID = 1.62  # kJ/(kg K), from SRC-7: 4.5 Wh/kg for 10 K
CP_MELT = 2.0  # kJ/(kg K), ASSUMED (as pet-1)
FUSION = 26.9e3 / 192.17  # kJ per kg of crystal (SRC-8)
CRYSTALLINITY = 0.40  # the least the resin sheet states (SRC-3)
T_IN, T_DRY, T_MELTING, T_MELT = 25.0, 160.0, 246.0, 280.0  # C (D-003)
CP_WATER, H_VAP = 4.18, 2257.0  # kJ/(kg K), kJ/kg at 100 C
CP_STEAM = 2.0  # kJ/(kg K)
H_EVAP_25 = 2442.0  # kJ/kg, water at 25 C


def solve(reject: float = REJECT, purge: float = PURGE, fines: float = FINES) -> dict[str, float]:
    """kg per kg of preforms (preforms counted with their 20 ppm of water)."""
    melt = 1.0 / (1.0 - reject)
    waste = melt * reject * purge
    regrind = melt * reject - waste
    dry_pet = (melt - regrind) * (1.0 - RESIDUAL)  # new PET into the dryer
    chips = dry_pet / (1.0 - MOISTURE) / (1.0 - fines)  # as delivered
    vapour = chips * (1.0 - fines) + regrind - melt
    return {"melt": melt, "waste": waste, "regrind": regrind, "chips": chips,
            "fines": chips * fines, "new_pet": chips * (1.0 - MOISTURE), "vapour": vapour}


def site(weight: float = WEIGHT) -> dict[str, float]:
    """The audited site per kg of preforms of the given weight."""
    kg = UNITS * weight
    gas = MMBTU * MJ_PER_MMBTU / kg
    return {"kwh": KWH / kg, "gas_mj": gas, "gas_kg": gas / HHV_CH4,
            "water": TGAL * 1000 * L_PER_GAL / kg}


def heat() -> dict[str, float]:
    """The least heat for drying and melting, kJ per kg of preforms."""
    b = solve()
    water = b["vapour"] * (CP_WATER * (100 - T_IN) + H_VAP + CP_STEAM * (T_DRY - 100))
    dry = b["melt"] * CP_SOLID * (T_DRY - T_IN)
    solid = b["melt"] * CP_SOLID * (T_MELTING - T_DRY)
    fusion = b["melt"] * CRYSTALLINITY * FUSION
    melt = b["melt"] * CP_MELT * (T_MELT - T_MELTING)
    return {"heat chips to the dryer": dry, "evaporate moisture": water,
            "heat to melting": solid, "melt crystals": fusion, "heat the melt": melt}


def balance() -> dict[str, dict[str, float]]:
    s, b = site(), solve()
    p1, p2 = EL_DRY * b["melt"] * RATE, EL_MELT * b["melt"] * RATE
    return {"P1": {"duty": round(p1, 2)}, "P2": {"duty": round(p2, 2)},
            "P3": {"duty": round(s["kwh"] * RATE - p1 - p2, 2)}}


def flowsheet() -> dict[str, dict]:
    sheet = yaml.safe_load((ROOT / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    return {s["id"]: s["state"]["design"] for s in sheet["streams"]}


def main() -> None:
    b, s, h, st = solve(), site(), heat(), flowsheet()
    print("audited site per 1,000 preforms and per kg at 23.5 g")
    print(f"  electricity {KWH / UNITS * 1000:.2f} kWh, {s['kwh']:.4f} kWh/kg")
    print(f"  gas (HHV)   {MMBTU * MJ_PER_MMBTU / UNITS * 1000:.2f} MJ, {s['gas_mj']:.4f} MJ/kg, {s['gas_kg']:.6f} kg/kg")
    print(f"  water       {TGAL * 1e6 * L_PER_GAL / UNITS:.2f} L, {s['water']:.4f} kg/kg")
    print("\nmaterial balance, kg/h: by hand, core")
    for name, sid in [("chips", "S1"), ("fines", "S2"), ("vapour", "S5"), ("melt", "S7"),
                      ("regrind", "S9"), ("waste", "S13")]:
        print(f"  {name:8s} {b[name] * RATE:10.3f} {st[sid]['flow']['value']:10.3f}")
    print(f"  new dry PET {b['new_pet']:.5f} kg/kg = 1 preforms + {b['waste']:.5f} waste + {b['fines']:.5f} fines")
    total = sum(h.values())
    print("\nleast heat for drying and melting, kJ per kg of preforms")
    for k, v in h.items():
        print(f"  {k:24s} {v:6.1f}")
    print(f"  total {total:.1f} kJ/kg = {total / 3600:.4f} kWh/kg, {total / 3600 / s['kwh']:.1%} of the audited electricity")
    energy = s["kwh"] * 3.6 + s["gas_kg"] * LHV_CH4
    evap = st["S15"]["flow"]["value"] / RATE * H_EVAP_25 / 1000
    print(f"\ncooling tower: evaporation {evap:.2f} MJ/kg of {energy:.2f} MJ/kg electricity and gas (LHV), {evap / energy:.0%}")
    print("\npreform weight, g: kWh/kg, MJ gas/kg, kg water/kg")
    for g in (11.2, 22.1, 23.5, 44.1):
        x = site(g / 1000)
        print(f"  {g:5.1f} {x['kwh']:.3f} {x['gas_mj']:.3f} {x['water']:.2f}")
    print("\nreject share, purge share: new dry PET, waste, kg/kg")
    for r, p in ((0.04, 0.10), (0.04, 0.0), (0.04, 1.0), (0.02, 0.10), (0.0057, 0.10)):
        x = solve(r, p)
        print(f"  {r:.4f} {p:.2f} {x['new_pet']:.4f} {x['waste']:.4f}")
    if path := os.environ.get("BALANCE_OUTPUT"):
        Path(path).write_text(json.dumps({"contract": "balance-output/1", "script": "scripts/balance.py",
                                          "cases": {"design": balance()}}, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
