"""DWSIM 9.0.5's NRTL package for the compounds of ethyl-acetate-1, as `cheme process simulate`
runs it (integrations.dwsim.solve with details, in the cheme-dwsim image): (1) the package's own
interaction parameters, (2) bubble points of binary liquids, to check the conversion of nrtl_sets.py
(A in cal/mol, tau = A / (R T)), (3) the molar enthalpies of the pure liquids and of the reactor
feed S4/S5 composition, for the heat-of-reaction and E-101 questions (DESIGN.md D-014).

Run (Docker running, `docker` on PATH):  uv run --project <core> python dwsim_probe.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chemeascode.integrations import dwsim  # noqa: E402

CAS = {"ETOH": "64-17-5", "HAC": "64-19-7", "EAC": "141-78-6", "H2O": "7732-18-5"}
P = 380e3


def feed(T, x, p=P, q=None):
    f = {"pressure_Pa": p, "mass_flow_kg_s": 1.0, "mole_fractions": x}
    if q is None:
        f["temperature_K"] = T
    else:
        f["vapor_fraction"] = q
    return f


def comp(**kw):
    x = {k: 0.0 for k in CAS}
    x.update(kw)
    return x


streams = {}
# bubble points at 101.325 kPa
for pair, xs in (
    (("ETOH", "H2O"), (0.2, 0.5, 0.8, 0.89)),
    (("EAC", "ETOH"), (0.2, 0.4, 0.54, 0.8)),
    (("EAC", "H2O"), (0.002, 0.005, 0.01, 0.9, 0.95)),
):
    for x in xs:
        a, b = pair
        streams[f"B|{a}|{b}|{x}"] = feed(None, comp(**{a: x, b: 1 - x}), 101325.0, 0.0)
# enthalpies: pure liquids at 298.15, 305.2, 363.15 and 382 K (380 kPa, liquid), the feed mixture
for T in (298.15, 305.2, 363.15, 382.0):
    for c in CAS:
        streams[f"H|{c}|{T}"] = feed(T, comp(**{c: 1.0}))
    streams[f"H|mix|{T}"] = feed(T, comp(ETOH=0.475062, HAC=0.473972, EAC=0.0422, H2O=0.008766))
    streams[f"H|prod|{T}"] = feed(T, comp(ETOH=0.00132698, HAC=0.000236989, EAC=0.515933, H2O=0.482503))
model = {
    "compounds": [{"id": k, "cas": v} for k, v in CAS.items()],
    "property_package": "NRTL",
    "streams": [{"id": sid, "kind": "material", "feed": f} for sid, f in streams.items()],
    "units": [],
}
out = dwsim.solve(model, details=True)
res = {}
for sid, s in out["streams"].items():
    r = {"T": s["temperature_K"], "H_kJ_kmol": s.get("molar_enthalpy_kJ_kmol"), "vf": s.get("vapor_fraction")}
    if "incipient" in s:
        r["y"] = s["incipient"]["mole_fractions"]
    res[sid] = r
json.dump({"pairs": out.get("interaction_parameters"), "streams": res}, sys.stdout, indent=1)
