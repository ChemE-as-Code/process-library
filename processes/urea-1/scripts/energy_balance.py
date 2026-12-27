# check-script: DESIGN.md D-016 (battery-limit enthalpy residual)
"""Independent 298.15 K ledger from the recorded design case. See D-016."""
import csv
import math
from pathlib import Path

import yaml

MW = dict(NH3=17.031, CO2=44.0095, H2O=18.0153, UREA=60.0553,
          BIURET=103.0798, N2=28.0134, O2=31.9988)
# kJ/mol, NH3 gas, water liquid. ASSUMED thermoneutral biuret formation.
HF = dict(NH3=-45.94, CO2=-393.51, H2O=-285.830, UREA=-333.39, N2=0, O2=0)
HF["BIURET"] = 2 * HF["UREA"] - HF["NH3"]
CP = dict(NH3=2.1, CO2=0.85, H2O=1.88, UREA=1.55, BIURET=1.55, N2=1.006, O2=1.006)


def enthalpy(key, state):
    x = state["composition"]["values"]
    flow = state["flow"]
    assert flow.get("basis", "mass") == "mass" and state["composition"]["basis"] == "mole_fraction"
    rate = flow["value"] / sum(MW[c] * f for c, f in x.items()) / 3600
    dt = state["temperature"]["value"] - 298.15
    formation = latent = sensible = 0
    for c, fraction in x.items():
        n = rate * fraction
        formation += n * HF[c] * 1000
        cp = CP[c]
        if c == "NH3" and key == "S1":
            latent -= n * 22700
            cp = 4.7
        if c == "H2O":
            if key in ("S45", "S51"):
                cp = 4.18
            else:
                latent += n * 44004
        sensible += n * MW[c] * cp * dt
    print(f"{key} formation {formation:.2f} phase {latent:.2f} sensible {sensible:.2f} kW")
    return formation + latent + sensible


def check_inventory(path, utilities, product_rate):
    """Check both the contributing stream IDs and the per-kg normalization."""
    with path.open(newline="", encoding="utf-8") as file:
        rows = [r for r in csv.DictReader(file) if r["kind"] == "energy"]
    if sorted(r["key"] for r in rows) != sorted(utilities):
        raise SystemExit("Unexpected or missing energy exchanges")
    for row in rows:
        key = row["key"]
        duties = utilities[key]
        total = sum(duties.values())
        specific = total / product_rate
        print(f"{key} {total} kW, {specific:.6f} kWh/kg")
        if (sorted(row["streams"].split()) != sorted(duties)
                or row["plant_unit"] != "kWh/h" or row["unit"] != "kWh"
                or float(row["plant"]) != total
                or not math.isclose(float(row["quantity"]), specific, rel_tol=0, abs_tol=5e-7)):
            raise SystemExit(f"{key} disagrees with flowsheet duties or S51 basis")


def main():
    root = Path(__file__).resolve().parents[1]
    sheet = yaml.safe_load((root / "process/flowsheet.yaml").read_text())
    utilities = {"feed:POWER": {}, "feed:MPS": {}, "product:CW": {}}
    residual = 0
    product_rate = None
    for stream in sheet["streams"]:
        key = stream["id"]
        state = stream["state"]["design"]
        if key in ("S1", "S3", "S4", "S50"):
            residual += enthalpy(key, state)
        elif key in ("S31", "S45", "S51", "S54"):
            residual -= enthalpy(key, state)
            if key == "S51":
                product_rate = state["flow"]["value"]
        elif stream.get("kind") == "energy":
            sign = int(stream["from"].startswith(("POWER.", "MPS."))) - int(stream["to"].startswith("CW."))
            duty = state["duty"]["value"]
            if sign:
                port = stream["from"] if sign > 0 else stream["to"]
                exchange = ("feed:" if sign > 0 else "product:") + port.split(".")[0]
                utilities[exchange][key] = duty
            print(f"{key} {duty} kW, boundary sign {sign}")
            residual += sign * duty
    print(f"in minus out {residual:.2f} kW")
    if not math.isfinite(residual) or abs(residual) > 5:
        raise SystemExit("Outside D-016 tolerance")
    if not product_rate or product_rate <= 0:
        raise SystemExit("Missing or invalid S51 production rate")
    check_inventory(root / "lca/inventory.csv", utilities, product_rate)


if __name__ == "__main__":
    main()
