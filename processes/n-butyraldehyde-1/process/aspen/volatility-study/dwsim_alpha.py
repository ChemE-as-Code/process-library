import sys, json
sys.path.insert(0, "/opt/cheme")
import dwsim_worker as w
out = []
for x in (0.05, 0.5, 0.95):
    for P in (75e3, 100e3, 130e3, 180e3, 240e3):
        model = {
            "compounds": [{"id": "NBAL", "cas": "123-72-8"}, {"id": "IBAL", "cas": "78-84-2"}],
            "property_package": "NRTL", "units": [],
            "streams": [{"id": "S1", "kind": "material", "feed": {
                "vapor_fraction": 0.0, "pressure_Pa": P, "mass_flow_kg_s": 1.0,
                "mole_fractions": {"NBAL": 1 - x, "IBAL": x}}}],
        }
        r = w.solve({"model": model, "save": None, "details": True})
        s = r["streams"]["S1"]
        y = s["phases"] and s.get("incipient", {}).get("mole_fractions")
        xl = s["phases"]["liquid"]["mole_fractions"]
        out.append({"x": x, "P": P, "T": s["temperature_K"], "xl": xl, "y": y,
                    "pairs": r.get("interaction_parameters")})
for o in out:
    xl, y = o["xl"], o["y"]
    a = (y["IBAL"] / xl["IBAL"]) / (y["NBAL"] / xl["NBAL"])
    print(f"x_I={o['x']:.2f} P={o['P']/1e3:6.1f} T={o['T']:7.2f} alpha={a:.4f}", file=sys.stderr)
print(json.dumps(out[0]["pairs"]), file=sys.stderr)
print(json.dumps({"ok": True}))
