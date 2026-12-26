"""Bubble-point K values of DWSIM 9.0.5's NRTL package for the C-201 pairs.

Run in the cheme-dwsim image with its worker as a module:
  docker run --rm -v <this folder>:/w --entrypoint /opt/venv/bin/python cheme-dwsim:9.0.5 /w/dwsim_alpha.py
"""
import json
import sys

sys.path.insert(0, "/opt/cheme")
import dwsim_worker as w  # noqa: E402

CAS = {"NBAL": "123-72-8", "IBAL": "78-84-2", "NBOL": "71-36-3", "IBOL": "78-83-1"}
# the liquids of the Aspen flashes (alpha-nrtl.inp): rectifying, middle, stripping, bottom
LIQ = {
    "A": (0.590, 0.0576, 0.312, 0.0411),
    "B": (0.0432, 0.00418, 0.810, 0.143),
    "C": (0.000874, 0.0000847, 0.853, 0.146),
    "D": (0.0000178, 0.00000173, 0.897, 0.103),
}
for case, x in LIQ.items():
    for P in (100e3, 125e3):
        s = sum(x)
        mf = {k: v / s for k, v in zip(CAS, x)}
        model = {
            "compounds": [{"id": k, "cas": c} for k, c in CAS.items()],
            "property_package": "NRTL",
            "units": [],
            "streams": [{"id": "S1", "kind": "material", "feed": {
                "vapor_fraction": 0.0, "pressure_Pa": P, "mass_flow_kg_s": 1.0, "mole_fractions": mf}}],
        }
        r = w.solve({"model": model, "save": None, "details": True})
        st = r["streams"]["S1"]
        y = st["phases"] and st.get("incipient", {}).get("mole_fractions")
        xl = st["phases"]["liquid"]["mole_fractions"]
        K = {k: y[k] / xl[k] for k in CAS}
        print(f"{case} P={P/1e3:.0f} T={st['temperature_K']:.2f} a(NBAL/IBOL)={K['NBAL']/K['IBOL']:.3f} "
              f"a(NBAL/NBOL)={K['NBAL']/K['NBOL']:.3f} a(IBOL/NBOL)={K['IBOL']/K['NBOL']:.4f}", file=sys.stderr)
print(json.dumps({"ok": True}))
