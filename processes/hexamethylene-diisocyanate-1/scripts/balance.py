"""HDI screening balance in kg/h and kW. Basis and assumptions in DESIGN.md."""
import json
import os
from pathlib import Path

# C H N O Cl, abridged atomic weights (IUPAC 2021)
atoms = dict(HMDA=(6, 16, 2, 0, 0), PH=(1, 0, 0, 1, 2), CB=(6, 5, 0, 0, 1),
             HDI=(8, 12, 2, 2, 0), HCL=(0, 1, 0, 0, 1))
mw = {k: sum(a*b for a, b in zip(row, (12.011, 1.008, 14.007, 15.999, 35.45)))
      for k, row in atoms.items()}


def balance():
    product = 1000
    crude = product / 0.985
    extent = crude / mw["HDI"]
    amine = extent * mw["HMDA"]
    excess = 2 * extent * mw["PH"]
    acid = 4 * extent * mw["HCL"]
    carrier = extent * mw["CB"]
    wash = 2 * crude
    solvent = carrier + wash
    # Ideal flash at 438.15 K. Only CB partitions between phases.
    wash_t = 438.15
    pressure = 35
    psat = 230  # kPa, ASSUMED
    gas = acid/mw["HCL"] + excess/mw["PH"]
    cb = solvent/mw["CB"]
    low, high = 0, cb
    for _ in range(60):
        v = (low + high)/2
        y = v/(gas + v)
        x = (cb - v)/(extent + cb - v)
        if pressure*y < psat*x:
            low = v
        else:
            high = v
    vapour = v*mw["CB"]
    liquid = solvent - vapour
    purge = excess * 0.005
    loss = solvent * 0.001
    streams = {}

    def add(tag, t, p, **mass):
        rate = sum(mass.values())
        streams[tag] = dict(flow=rate, pressure=p, temperature=t,
                            composition={k: v/rate for k, v in mass.items()})

    add("S1", 333, 200, HMDA=amine)
    add("S2", 293, 500, PH=excess+purge)
    add("S3", 298, 150, CB=loss)
    add("S4", 593.15, 35, HDI=crude, PH=excess, HCL=acid, CB=carrier)
    add("S5", wash_t, pressure, PH=excess, HCL=acid, CB=vapour)
    add("S6", wash_t, pressure, HDI=crude, CB=liquid)
    add("S7", 293, 500, PH=excess-purge)
    add("S8", 303, 150, HCL=acid)
    add("S9", 303, 110, PH=purge)
    add("S10", 310, 150, CB=liquid-loss)
    add("S11", 400, 5, HDI=crude, CB=loss)
    add("S12", 303, 110, HDI=product)
    add("S13", 400, 5, HDI=crude-product, CB=loss)
    add("S14", 310, 150, CB=carrier)
    add("S15", wash_t, 350, CB=wash)
    add("S16", 310, 150, CB=vapour)
    # Electric vaporisation and superheat, compression allowance, two reboilers.
    heat = (amine*800 + 2*excess*450 + carrier*650)/3600
    power = 0.1*product*(gas + v)/gas
    reheat = wash*1.5*(wash_t - 310)/3600
    strip = (liquid-loss)*1.5*320/3600
    finish = product*1.5*300/3600
    cooling = heat + reheat + strip + finish + power + extent*150000/3600
    for i, duty in enumerate((heat, power, strip, finish, cooling, reheat), 1):
        streams[f"Q{i}"] = {"duty": duty}

    def total(ids, element=None):
        def factor(k):
            return 1 if element is None else atoms[k][element]/mw[k]
        return sum(streams[i]["flow"] * sum(x*factor(k) for k, x in
                   streams[i]["composition"].items()) for i in ids.split())

    for left, right in [("S1 S2 S3", "S8 S9 S12 S13"), ("S1 S2 S7 S14", "S4"),
                        ("S4 S15", "S5 S6"), ("S5", "S7 S8 S9 S16"),
                        ("S6", "S10 S11"), ("S11", "S12 S13"), ("S3 S10 S16", "S14 S15")]:
        for element in (None, *range(5)):
            assert abs(total(left, element)-total(right, element)) < 1e-8, (left, element)
    return streams


if __name__ == "__main__":
    result = balance()
    for tag, state in result.items():
        print(tag, state.get("flow", state.get("duty")))
    if path := os.getenv("BALANCE_OUTPUT"):
        Path(path).write_text(json.dumps({"contract": "balance-output/1",
            "script": "scripts/balance.py", "cases": {"design": result}}))
