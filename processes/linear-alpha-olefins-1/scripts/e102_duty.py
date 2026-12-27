# check-script: DESIGN.md D-018 (E-102 duty)
# /// script
# dependencies = ["thermo==0.6.1", "pyyaml"]
# ///
"""Check Q4 independently with Peng-Robinson. Run with uv run scripts/e102_duty.py."""

from pathlib import Path

import yaml
from thermo import CEOSGas, CEOSLiquid, ChemicalConstantsPackage, FlashVL, PRMIX

process = Path(__file__).resolve().parents[1] / "process"
streams = yaml.safe_load((process / "flowsheet.yaml").read_text())["streams"]
states = {s["id"]: s["state"]["design"] for s in streams if s["id"] in ("S6", "S7", "Q4")}
feed, outlet = states["S6"], states["S7"]
zs = feed["composition"]["values"]
components = yaml.safe_load((process / "materials.yaml").read_text())["components"]
cas = {c["id"]: c["cas"] for c in components}
constants, props = ChemicalConstantsPackage.from_IDs([cas[key] for key in zs])
kwargs = dict(Tcs=constants.Tcs, Pcs=constants.Pcs, omegas=constants.omegas)
gas = CEOSGas(PRMIX, kwargs, HeatCapacityGases=props.HeatCapacityGases)
liquid = CEOSLiquid(PRMIX, kwargs, HeatCapacityGases=props.HeatCapacityGases)
flash = FlashVL(constants, props, gas=gas, liquid=liquid)
fractions = [x / sum(zs.values()) for x in zs.values()]
hot, cold = [s["temperature"]["value"] for s in (feed, outlet)]
pin, pout = [s["pressure"]["value"] * 1000 for s in (feed, outlet)]  # Pa
enthalpies = []
for temperature in (cold, 345, 350, 355, hot):
    pressure = pout + (pin - pout) * (temperature - cold) / (hot - cold)
    state = flash.flash(T=temperature, P=pressure, zs=fractions)
    if state.phase != "L":
        raise SystemExit(f"Expected liquid at {temperature} K, got {state.phase}")
    enthalpies.append(state.H_mass() / 1000)  # kJ/kg

duty = feed["flow"]["value"] / 3600 * (enthalpies[-1] - enthalpies[0])
design = states["Q4"]["duty"]["value"]
print(f"Peng-Robinson {duty:.1f} kW, design {design} kW")
if abs(duty - design) > 0.02 * design:
    raise SystemExit("Q4 differs from the independent calculation by more than 2%")
