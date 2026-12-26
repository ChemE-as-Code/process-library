"""Mass, heat and power balance of the hydraulic oil blending train (DESIGN.md D-003 to D-007).

The flowsheet's feeds and its filter split come from here, and so do its duties and powers:
core solves the material balance of the mixers itself, but has no liquid heat capacity of an
undefined petroleum fraction. The script also screens the grade: the blend's viscosity at 100 C
from the nominal viscosities of lube-base-oils-1's two grades (Refutas blending index), beside the
same calculation on the two base oils whose finished oil was measured (SRC-1).

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file). Python standard library only.
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

# ---- basis (D-002, D-005), ASSUMED -----------------------------------------------------------
PRODUCT = 3125.0  # kg/h, 25 kt/a in 8000 h
BATCH = 20000.0  # kg of finished oil per batch
OIL_LOSS = 0.002  # share of the blend that leaves with spent filter elements, samples and drains

# ---- formulation (D-003): wt% of the blend as supplied, SRC-1 reference formulation F-0 --------
ADDITIVES = {
    "ZDDP": 0.45,  # zinc dialkyldithiophosphate, anti-wear
    "ADPA": 0.25,  # alkylated diphenylamine, antioxidant
    "HPAO": 0.15,  # hindered phenolic ester, antioxidant
    "MINOR": 0.06 + 0.03 + 0.015 + 0.10,  # rust inhibitor, metal deactivator, demulsifier, pour point depressant
    "PDMS": 0.005,  # siloxane defoamer
}
HEAVY_SHARE = 0.28  # N500 share of the base oil, SRC-1 (N150:N500 = 72:28 by weight)

# ---- thermal and mechanical data (D-004, D-006) ------------------------------------------------
T_STORE = 293.15  # K, base oils and additives (ASSUMED)
T_BLEND = 333.15  # K, blending temperature (SRC-1: 60 C)
T_PROD = 313.15  # K, finished oil to storage (ASSUMED)
SG = {"light": 0.8594, "heavy": 0.8712, "product": 0.864}  # density at 15 C, g/cm3 (SRC-1)
DP_CHARGE = 500.0  # kPa, charge pump P-101 (ASSUMED)
DP_FILTER = 800.0  # kPa, filter and loading pump P-102 (ASSUMED)
ETA_PUMP = 0.50  # pump and motor on viscous oil (ASSUMED)
P_AGIT = 1.0  # kW per m3 of blend (ASSUMED)
H_AGIT = 1.25  # h per batch the agitator runs: additive dosing 0.5 h (ASSUMED) and 45 min (SRC-1)

# ---- viscosity at 100 C, mm2/s (D-003) -----------------------------------------------------------
KV100_LIBRARY = (6.0, 10.0)  # nominal: lube-base-oils-1's medium and heavy neutral ("about")
KV100_SOURCE = (5.31, 11.02)  # the two virgin base oils of SRC-1
KV100_MEASURED = 6.84  # its finished oil F-0


def cp(t_k: float, sg: float) -> float:
    """kJ/(kg K) of a liquid petroleum oil: Cragoe 1929 (SRC-2), equation 5."""
    t_f = (t_k - 273.15) * 1.8 + 32.0
    return 4.1868 * (0.388 + 0.00045 * t_f) / math.sqrt(sg)


def refutas(kv: tuple[float, float], heavy: float) -> float:
    """Blend viscosity, mm2/s, by the Refutas viscosity blending index on mass fractions."""
    vbn = [14.534 * math.log(math.log(v + 0.8)) + 10.975 for v in kv]
    mix = (1 - heavy) * vbn[0] + heavy * vbn[1]
    return math.exp(math.exp((mix - 10.975) / 14.534)) - 0.8


def main() -> None:
    blend = PRODUCT / (1 - OIL_LOSS)
    w = {k: v / 100 for k, v in ADDITIVES.items()}
    base = 1 - sum(w.values())
    light, heavy = blend * base * (1 - HEAVY_SHARE), blend * base * HEAVY_SHARE
    oil = light + heavy
    aox = blend * (w["ADPA"] + w["HPAO"])

    # heat: the base oil is heated so that the blend with the cold additives is at T_BLEND; one heat
    # capacity (that of the finished oil's density) for the additives, 1 % of the mass
    sg_oil = (light + heavy) / (light / SG["light"] + heavy / SG["heavy"])
    t_mean = (T_STORE + T_BLEND) / 2
    q_heat = blend * cp(t_mean, sg_oil) * (T_BLEND - T_STORE) / 3600
    t_hot = T_STORE + (T_BLEND - T_STORE) * blend / oil
    q_cool = PRODUCT * cp((T_BLEND + T_PROD) / 2, SG["product"]) * (T_BLEND - T_PROD) / 3600

    # power: kW = kg/h / 3600 / (kg/m3) * kPa / eta; the agitator's energy per batch as an average
    p_charge = oil / 3600 / (sg_oil * 1000) * DP_CHARGE / ETA_PUMP
    p_filter = blend / 3600 / (SG["product"] * 1000) * DP_FILTER / ETA_PUMP
    p_agit = P_AGIT * BATCH / (SG["product"] * 1000) * H_AGIT * PRODUCT / BATCH

    r = lambda x, n=4: round(x, n)  # noqa: E731
    streams = {
        "S1": {"flow": r(light), "composition": {"BOM": 1.0}},
        "S2": {"flow": r(heavy), "composition": {"BOH": 1.0}},
        "S5": {"temperature": r(t_hot, 2)},
        "S6": {"flow": r(blend * w["ZDDP"]), "composition": {"ZDDP": 1.0}},
        "S7": {"flow": r(aox), "composition": {"ADPA": 0.625, "HPAO": 0.375}},
        "S8": {"flow": r(blend * w["MINOR"]), "composition": {"MINOR": 1.0}},
        "S9": {"flow": r(blend * w["PDMS"]), "composition": {"PDMS": 1.0}},
        "Q1": {"duty": r(q_heat, 2)},
        "Q2": {"duty": r(q_cool, 2)},
        "P1": {"duty": r(p_charge, 3)},
        "P2": {"duty": r(p_agit, 3)},
        "P3": {"duty": r(p_filter, 3)},
    }
    power = p_charge + p_agit + p_filter
    t = PRODUCT / 1000
    print(f"blend {blend:.2f} kg/h for {PRODUCT:.0f} kg/h of product; base oil {100 * base:.3f} wt% of the blend")
    print(f"batches per year {PRODUCT * 8000 / BATCH:.0f}, one every {BATCH / PRODUCT:.2f} h")
    for sid, s in streams.items():
        print(sid, s)
    print(f"steam heat {q_heat / t:.1f} kWh/t, cooling {q_cool / t:.1f} kWh/t, electricity {power / t:.2f} kWh/t, "
          f"heat and electricity {(q_heat + power) / t:.1f} kWh/t")
    print(f"KV100 of the blend: library grades {refutas(KV100_LIBRARY, HEAVY_SHARE):.2f} mm2/s; SRC-1's base oils "
          f"{refutas(KV100_SOURCE, HEAVY_SHARE):.2f} against {KV100_MEASURED} measured on its finished oil")
    write_balance_output({"design": streams})


def write_balance_output(cases: dict) -> None:
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script (ADR 0027)."""
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
