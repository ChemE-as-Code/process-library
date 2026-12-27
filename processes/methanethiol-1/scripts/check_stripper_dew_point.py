# check-script: DESIGN.md D-008 (dew point of the stripper overhead S20)
"""Dew and bubble point of the H2S stripper overhead S20 (DESIGN.md D-008).

DWSIM's shortcut column reports the temperature of a partial condenser as the bubble point of
the distillate's composition; the vapour distillate of a partial condenser leaves at its dew
point. This script computes both for S20 (design case of process/flowsheet.yaml) with the
Peng-Robinson equation of state of `thermo` (no interaction parameters, as the simulation), so
that the chilled-water duty of C-301 can be checked against a realistic condenser temperature.

Run from the project folder: ``cheme run scripts/check_stripper_dew_point.py``.
"""

from __future__ import annotations

from pathlib import Path

import yaml
from thermo import ChemicalConstantsPackage, CEOSGas, CEOSLiquid, FlashVL, PRMIX

# component id of process/materials.yaml -> name thermo knows
NAMES = {
    "H2S": "hydrogen sulfide",
    "MESH": "methanethiol",
    "DME": "dimethyl ether",
    "COS": "carbonyl sulfide",
    "CO2": "carbon dioxide",
    "H2": "hydrogen",
    "DMS": "dimethyl sulfide",
    "MEOH": "methanol",
    "H2O": "water",
}


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    flowsheet = yaml.safe_load((root / "process" / "flowsheet.yaml").read_text())
    stream = next(s for s in flowsheet["streams"] if s["id"] == "S20")
    state = stream["state"]["design"]
    pressure_pa = state["pressure"]["value"] * 1000.0
    values = {k: v for k, v in state["composition"]["values"].items() if k in NAMES and v > 1e-6}
    total = sum(values.values())
    ids = list(values)
    zs = [values[k] / total for k in ids]

    constants, properties = ChemicalConstantsPackage.from_IDs([NAMES[k] for k in ids])
    eos = dict(Tcs=constants.Tcs, Pcs=constants.Pcs, omegas=constants.omegas)
    gas = CEOSGas(PRMIX, eos_kwargs=eos, HeatCapacityGases=properties.HeatCapacityGases)
    liquid = CEOSLiquid(PRMIX, eos_kwargs=eos, HeatCapacityGases=properties.HeatCapacityGases)
    flash = FlashVL(constants, properties, liquid=liquid, gas=gas)

    dew = flash.flash(P=pressure_pa, VF=1.0, zs=zs).T
    bubble = flash.flash(P=pressure_pa, VF=0.0, zs=zs).T
    print(f"S20 at {pressure_pa / 1000:.0f} kPa(a): " + ", ".join(f"{k} {z:.4f}" for k, z in zip(ids, zs)))
    print(f"simulated (DWSIM shortcut): {state['temperature']['value']:.2f} K")
    print(f"dew point (thermo PR):      {dew:.2f} K")
    print(f"bubble point (thermo PR):   {bubble:.2f} K")


if __name__ == "__main__":
    main()
