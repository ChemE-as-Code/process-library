"""Duties of propane-1-3-diol-fermentation-1, from the propagated material balance.

The material balance is solved by `cheme process propagate` (stated yields, recoveries and the
design specifications of process/flowsheet.yaml). This script adds the energy side, which core
cannot compute for a culture broth: it reads the stream flows from the flowsheet and turns them
into the duties of the heat, power and cooling streams with the heuristics of DESIGN.md D-010.
Every number here is ASSUMED; none is a measured or licensor value.

Run it with `cheme run scripts/balance.py`; it prints the duties and, with BALANCE_OUTPUT set,
writes them for scripts/check_balance_scripts.py (ADR 0027).
"""
import json
import os
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parents[1]
SHEET = yaml.safe_load((HERE / "process" / "flowsheet.yaml").read_text())
CASE = "design"

# --- heuristics (DESIGN.md D-010) -------------------------------------------------------------
LATENT_WATER = 2300.0      # kJ/kg, water at the evaporator and column pressures (ASSUMED)
LATENT_DIOL = 600.0        # kJ/kg, 1,3-propanediol at the column's vacuum (ASSUMED)
EFFECTS = 3                # evaporator effects (ASSUMED)
REFLUX_C1 = 0.5            # dehydration column (ASSUMED)
REFLUX_C2 = 0.8            # product column (ASSUMED)
HEAT_PER_O2 = 460_000.0    # kJ per kmol of oxygen consumed: the oxycaloric equivalent (ASSUMED)
AGITATION = 2.0            # kW per m3 of working volume (ASSUMED)
BROTH_DENSITY = 1040.0     # kg/m3 (ASSUMED)
BATCH_TIME = 40.0          # h from inoculation to harvest (ASSUMED)
COMPRESSOR_EFF = 0.70      # shaft to adiabatic (ASSUMED)
P_AIR_IN, P_AIR_OUT = 101.325, 250.0   # kPa(a), the flowsheet's air pressure
T_AIR_IN = 298.15          # K at the compressor suction (ASSUMED)
KAPPA = 1.4                # air, ideal gas
R = 8.314                  # kJ/(kmol K)
PUMPS_AND_VACUUM = 150.0   # kW, lump (ASSUMED, not sized)


def flow(sid):
    return SHEET_STREAMS[sid]["state"][CASE]["flow"]["value"]


def molar_mass(sid):
    """kg/kmol of a stream, from its mole fractions and process/materials.yaml."""
    comp = SHEET_STREAMS[sid]["state"][CASE]["composition"]
    assert comp["basis"] == "mole_fraction", sid
    return sum(x * MASSES[c] for c, x in comp["values"].items())


SHEET_STREAMS = {s["id"]: s for s in SHEET["streams"]}
MASSES = {c["id"]: c["molar_mass"]
          for c in yaml.safe_load((HERE / "process" / "materials.yaml").read_text())["components"]}

# --- oxygen consumed, from the fermenter's reaction extents ------------------------------------
# BIOF is the only reaction that uses oxygen: 4.1835 kmol O2 per kmol of glucose it converts.
R1 = next(s for s in SHEET["steps"] if s["id"] == "R1")
sel = R1["selectivity"]
bio_per_glc = 1.73                      # BIOF: kmol cell mass per kmol glucose
o2_per_glc = 4.1835                     # BIOF: kmol O2 per kmol glucose
glc_in = flow("S1") * SHEET_STREAMS["S1"]["state"][CASE]["composition"]["values"]["GLC"] / MASSES["GLC"]
biof_extent = sel["products"]["BIO"] / bio_per_glc * glc_in     # kmol/h
o2_consumed = o2_per_glc * biof_extent                          # kmol/h

# --- duties -------------------------------------------------------------------------------------
q1 = flow("S14") * LATENT_WATER / EFFECTS / 3600.0                       # evaporator, first effect
q2 = flow("S16") * (1 + REFLUX_C1) * LATENT_WATER / 3600.0               # C-101 reboiler
q3 = flow("S18") * (1 + REFLUX_C2) * LATENT_DIOL / 3600.0                # C-102 reboiler
air = flow("S3") / molar_mass("S3")                                      # kmol/h
work_per_kmol = (KAPPA / (KAPPA - 1)) * R * T_AIR_IN * (
    (P_AIR_OUT / P_AIR_IN) ** ((KAPPA - 1) / KAPPA) - 1)                 # kJ/kmol, adiabatic
w1 = air * work_per_kmol / COMPRESSOR_EFF / 3600.0                       # air compressor
volume = flow("S9") / BROTH_DENSITY * BATCH_TIME                         # m3 working volume
w2 = AGITATION * volume                                                  # agitation
w3 = PUMPS_AND_VACUUM
qc1 = o2_consumed * HEAT_PER_O2 / 3600.0                                 # fermenter cooling
qc2 = q1 + q2 + q3                                                       # condensers, lumped

duties = {"Q1": q1, "Q2": q2, "Q3": q3, "W1": w1, "W2": w2, "W3": w3, "QC1": qc1, "QC2": qc2}

# The heat the fermenter must remove is the oxygen uptake's; no cooling water is sized here.
assert o2_consumed > 0 and volume > 0
# Every duty the flowsheet cites from this script must be produced here.
cited = {s["id"] for s in SHEET["streams"]
         if str(s.get("state", {}).get(CASE, {}).get("duty", {}).get("source", "")
                ).startswith("scripts/balance.py")}
assert cited <= set(duties), sorted(cited - set(duties))

for sid, value in duties.items():
    print(f"{sid}: {value:.1f} kW")
print(f"oxygen consumed {o2_consumed:.3f} kmol/h, working volume {volume:.0f} m3, "
      f"air {air:.1f} kmol/h")
print(f"power per kg of product: {(w1 + w2 + w3) / flow('S18'):.3f} kWh/kg; "
      f"heat per kg: {(q1 + q2 + q3) / flow('S18'):.3f} kWh/kg")

if target := os.getenv("BALANCE_OUTPUT"):
    Path(target).write_text(json.dumps(
        {"contract": "balance-output/1",
         "script": "scripts/balance.py",
         "cases": {CASE: {sid: {"duty": value} for sid, value in duties.items()}}}, indent=2))
