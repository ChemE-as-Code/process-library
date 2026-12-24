"""Writes process/reactions.yaml of nitromethane-1 from the stoichiometry in nm_balance.py and the
ideal-gas formation enthalpies of process/materials.yaml (provenance script, DESIGN.md D-004).
Run: cheme run scripts/gen_reactions.py   (then cheme fmt is not needed: plain YAML)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nm_balance as nb  # noqa: E402

EQ = {
 "NIT_NM": "C3H8 + 5/3 HNO3 -> CH3NO2 + CH3CHO + 2/3 NO + 4/3 H2O",
 "NIT_NE": "C3H8 + 5/3 HNO3 -> C2H5NO2 + CH2O + 2/3 NO + 4/3 H2O",
 "NIT_2NP": "C3H8 + HNO3 -> 2-C3H7NO2 + H2O",
 "NIT_1NP": "C3H8 + HNO3 -> 1-C3H7NO2 + H2O",
 "OX_ACET": "C3H8 + 4/3 HNO3 -> (CH3)2CO + 4/3 NO + 5/3 H2O",
 "OX_CO2_NO": "C3H8 + 20/3 HNO3 -> 3 CO2 + 20/3 NO + 22/3 H2O",
 "OX_CO2_N2O": "C3H8 + 5 HNO3 -> 3 CO2 + 5/2 N2O + 13/2 H2O",
 "OX_CO2_N2": "C3H8 + 4 HNO3 -> 3 CO2 + 2 N2 + 6 H2O",
}
OTHER = {
 "ABS_NO": ({"NO": -1.0, "O2": -0.75, "H2O": -0.5, "HNO3": 1.0}, "NO + 3/4 O2 + 1/2 H2O -> HNO3", "NO", nb.NO_RECOVERY,
            "D-006: NO recovery in the absorber, ASSUMED"),
 "COMB_C3": ({"C3H8": -1.0, "O2": -5.0, "CO2": 3.0, "H2O": 4.0}, "C3H8 + 5 O2 -> 3 CO2 + 4 H2O", "C3H8", 1.0,
             "D-006: complete oxidation of the propane slip in the thermal oxidiser, ASSUMED"),
 "COMB_ACH": ({"ACH": -1.0, "O2": -2.5, "CO2": 2.0, "H2O": 2.0}, "CH3CHO + 5/2 O2 -> 2 CO2 + 2 H2O", "ACH", 1.0, "D-007: complete combustion of the light ends in the heater, ASSUMED"),
 "COMB_FA": ({"FA": -1.0, "O2": -1.0, "CO2": 1.0, "H2O": 1.0}, "CH2O + O2 -> CO2 + H2O", "FA", 1.0, "D-007: as COMB_ACH"),
 "COMB_ACET": ({"ACET": -1.0, "O2": -4.0, "CO2": 3.0, "H2O": 3.0}, "(CH3)2CO + 4 O2 -> 3 CO2 + 3 H2O", "ACET", 1.0, "D-007: as COMB_ACH"),
 "COMB_NM": ({"NM": -1.0, "O2": -0.75, "CO2": 1.0, "H2O": 1.5, "N2": 0.5}, "CH3NO2 + 3/4 O2 -> CO2 + 3/2 H2O + 1/2 N2", "NM", 1.0, "D-007: as COMB_ACH; fuel nitrogen to N2 (ASSUMED, fuel-NOx not estimated)"),
 "COMB_NE": ({"NE": -1.0, "O2": -2.25, "CO2": 2.0, "H2O": 2.5, "N2": 0.5}, "C2H5NO2 + 9/4 O2 -> 2 CO2 + 5/2 H2O + 1/2 N2", "NE", 1.0, "D-007: as COMB_NM"),
 "COMB_CH4": ({"CH4": -1.0, "O2": -2.0, "CO2": 1.0, "H2O": 2.0}, "CH4 + 2 O2 -> CO2 + 2 H2O", "CH4", 1.0,
              "D-007: complete combustion in the fired heater, ASSUMED"),
}
c3_in = nb.META["c3_in"] * nb.F
n_re = nb.F
out = ["""# Reactions of the propane nitration (DESIGN.md D-004). Schema cheme/reactions/v1. Lumped, stoichiometric
# set: the split of the propane that reacts over the seven routes is a SPECIFICATION (ASSUMED, D-004), not a
# kinetic prediction; the mix of the four nitroalkanes anchors on the vapour-phase case of US 8,410,323 B2.
# Heats of reaction from the ideal-gas formation enthalpies of process/materials.yaml at 298.15 K
# (kJ per kmol of the extent as written). Conversions are fractions of the propane in the reactor feed.
# Formaldehyde and acetaldehyde stand for all light aldehydes (D-005). Sourced conversion model, not kinetics.
schema: cheme/reactions/v1
kind: reactions
reactions:"""]
def dh(st):
    return sum(nu * nb.HFG[c] * 1000 for c, nu in st.items())
def fmt(x):
    return repr(round(x, 12))
for rid, eq in EQ.items():
    st = nb.RXN[rid]
    frac = nb.EXT[rid] * n_re / c3_in
    out.append(f"""  - id: {rid}
    equation: {eq}
    stoichiometry: {{{', '.join(f'"{c}": {fmt(v)}' for c, v in st.items())}}}
    reversible: false
    conversion: {{key: C3H8, value: {fmt(frac)}, provenance: assumed, source: "D-004: extent {fmt(nb.EXT[rid])} per propane reacted, one-pass propane conversion {fmt(n_re/c3_in)} (scripts/nm_balance.py)"}}
    heat_of_reaction: {{value: {round(dh(st), 3)}, provenance: calculated, source: "ideal-gas formation enthalpies of process/materials.yaml at 298.15 K"}}
    catalyst: none (homogeneous free-radical vapour-phase reaction)
    sources:
      - "US 8,410,323 B2 (vapour-phase case: 70 wt% HNO3, 185 psi, 370 C, 2.3 s, propane:HNO3 4:1; crude split after the neutralisation and water wash)"
      - "US 2,418,241 (vapour phase, 75-78 wt% HNO3, propane:acid 4-6:1: about 37 mol% of the acid to nitroalkanes, about 57 % reduced to NO)"
      - "US 8,519,199 B2 / WO2009129099A1 (liquid phase, 235-285 C, 1400 psi: N2O 0.03-0.15 kg per kg of nitroalkanes, an upper analogue, NOT this regime)"
      - "US 3,272,874 (vapour-phase nitration of propane with 69 wt% HNO3, 425 C; split without additive)"
      - "CN104003885A (300-450 C, 0-1 MPa, 0.5-2 s, propane:HNO3 2-6; selectivities)"
""")
for rid, (st, eq, key, val, src) in OTHER.items():
    out.append(f"""  - id: {rid}
    equation: {eq}
    stoichiometry: {{{', '.join(f'"{c}": {fmt(v)}' for c, v in st.items())}}}
    reversible: false
    conversion: {{key: "{key}", value: {fmt(val)}, provenance: assumed, source: "{src}"}}
    heat_of_reaction: {{value: {round(dh(st), 3)}, provenance: calculated, source: "ideal-gas formation enthalpies of process/materials.yaml at 298.15 K (water as vapour)"}}
    catalyst: none
    sources: ["stoichiometry"]
""")
Path(__file__).resolve().parent.parent.joinpath("process", "reactions.yaml").write_bytes("\n".join(out).encode("utf-8"))
print("wrote process/reactions.yaml")
