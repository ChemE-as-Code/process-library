# check-script: DESIGN.md D-008 (CR401 yield against the solubility table)
"""Cross-check of CR401's imposed yield with the solubility table of tris in water-methanol (DESIGN.md D-008).

Run with `cheme run scripts/solubility_check.py`. CR401 is an imposed-yield crystalliser because the table
crystalliser of core (ADR 0091) takes no further dissolved component than the antisolvent, and the liquor of the
refining holds traces of serinol, N-methyl tris and formaldehyde (any trace is refused). This script reads the
converged feeds of CR401 (streams S34 and S35) and calls core's table crystalliser with the impurities left out:
the table is Table 2 of Schindler, Robinson and Bates (1968) (mol of tris per kg of solvent at 15, 25 and 35 C and
0 to 100 wt% methanol). It prints the crystals the table predicts at 288.15 K for the liquor's water, tris and
methanol, and the yield, against the flowsheet's imposed yield (the 'yield' of CR401 in process/flowsheet.yaml).
The impurities' effect on the solubility is not counted (no open data): the prediction is the pure-system value.
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

from chemeascode.domains.process.crystallization import (
    Liquor,
    Slurry,
    crystal_form,
    solve_train,
    table_solubility,
)
from chemeascode.domains.process.schema import Solubility

ROOT = Path(__file__).resolve().parents[1]
MM = {"H2O": 18.015, "MEOH": 32.042, "TRIS": 121.135, "TRIS_S": 121.135}
METHANOL_WT = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
TRIS_15C = [4.593, 3.940, 3.363, 2.845, 2.382, 1.920, 1.455, 1.022, 0.6727, 0.3700, 0.2186]
TRIS_25C = [5.780, 5.092, 4.450, 3.821, 3.223, 2.622, 2.009, 1.440, 0.9359, 0.5368, 0.2918]
# 35 C at 70 wt% methanol: 2.503 as read from the archive.org text; it breaks the trend of its row (about 2.0 expected
# from the 15 and 25 C rows) and may be an OCR error, not re-checked against the scanned page. The check at 288 K
# uses the 15 C row only, so it does not depend on it.
TRIS_35C = [7.261, 6.550, 5.827, 5.087, 4.366, 3.610, 2.813, 2.503, 1.356, 0.8443, 0.4266]
SOURCE = "Schindler, Robinson, Bates 1968, J. Res. NBS 72A(2):141-148, Table 2"


def mass_flows(stream: dict) -> dict[str, float]:
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    vals = comp["values"]
    if comp["basis"] == "mole_fraction":
        mm = sum(x * MM.get(k, 100.0) for k, x in vals.items())
        return {k: flow * x * MM.get(k, 100.0) / mm for k, x in vals.items()}
    return {k: flow * x for k, x in vals.items()}


def main() -> int:
    doc = yaml.safe_load((ROOT / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    streams = {s["id"]: s for s in doc["streams"]}
    f34 = mass_flows(streams["S34"])
    f35 = mass_flows(streams["S35"])
    solute = f34.get("TRIS", 0.0) + f34.get("TRIS_S", 0.0)
    water = f34.get("H2O", 0.0) + f35.get("H2O", 0.0)
    methanol = f34.get("MEOH", 0.0) + f35.get("MEOH", 0.0)
    spec = Solubility(
        unit="mol/kg_solvent",
        table={"antisolvent": "MEOH", "temperatures": [288.15, 298.15, 308.15], "fractions": METHANOL_WT,
               "values": [TRIS_15C, TRIS_25C, TRIS_35C]},
        provenance="given",
        source=SOURCE,
    )
    form = crystal_form("C4H11NO3", "H2O", "C4H11NO3")
    liquor = Liquor(molar_mass={"MEOH": MM["MEOH"]}, basis="liquor", antisolvent="MEOH",
                    composition=lambda w: table_solubility(spec, 288.15, w, MM["TRIS"]))
    result = solve_train(Slurry(solute=solute, solvent=water, spectators={"MEOH": methanol}), form,
                         temperature=288.15, liquor=liquor)
    imposed = next(s for s in doc["steps"] if s["id"] == "CR401")["crystallizer"]["yield"]["value"]
    w = methanol / (methanol + water)
    print(f"feed: tris {solute:.1f} kg/h, water {water:.1f}, methanol {methanol:.1f}; solute-free methanol fraction {w:.3f}")
    print(f"table at 288.15 K: solubility {result.liquor['solubility']:.4f} kg tris per kg of solvent")
    print(f"crystals predicted {result.crystals_formed:.1f} kg/h = {result.crystals_formed / solute:.3f} of the tris; imposed yield {imposed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
