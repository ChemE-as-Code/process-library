"""What core cannot calculate in the by-product coke oven plant (DESIGN.md D-005 to D-010, L-1).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml: the yield
step of the ovens, the separators, the Claus plant, the underfiring and the design specifications.
This script reads the streams propagate wrote and gives what core has no model for:

- the heat of carbonisation Q1 (D-007): sensible heat of the hot coke and of the raw gas, the
  evaporated coal moisture and the surface losses of the battery; and the clean gas whose lower
  heating value covers it with the waste gas loss: the target of the design specification
  `underfiring` (S21);
- the quench water (D-005) evaporated by the hot coke: the ratio of the specification
  `quench-water` (S6 per S4). Run propagate and this script in turn until neither target changes
  (it prints the changes);
- the cooling duties Q2 and Q4, the steam Q3 and the powers P1 and P2 (D-008);
- checks (D-004, D-009 to D-011): element, ash and mass balances over the plant and every block, the
  yields and the gas against the BREF's ranges, the energy balance on lower heating values, the
  direct CO2 and SO2, the allocation shares.

Enthalpies: NASA Glenn polynomials (McBride, Gordon and Reno 1993) that Cantera ships
(nasa_condensed.yaml for graphite and silica, nasa_gas.yaml for the gases). Coke is graphite with
silica; its bound H and N are counted as gases. The heat of the pyrolysis reactions is taken as zero:
Sciazko et al. (2020), Table 8, give -26.5 kJ per kg of coal for the blend. Heating values are lower ones
at 298.15 K from the same data; the coal's is measured (Sciazko et al. 2020, Table 2).

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import cantera as ct
import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
VM = 22.414  # Nm3/kmol, ideal gas at 273.15 K and 101.325 kPa
R = 8.314462618

# design inputs (DESIGN.md), with their sources
COAL_LHV = 32357.0  # kJ/kg dry coal, D-003: Sciazko et al. (2020) Table 2, net calorific values of the
#                     air-dried coals brought to the dry basis (2442 kJ/kg water) and mixed by Table 6
SURFACE = 545.0  # MJ/t coke, surface radiation of the example plant (Iron and Steel BREF Figure 5.11)
STEAM = 188.0  # MJ/t coke, steam input of the same plant (Figure 5.11)
ELECTRICITY = 63.0  # MJ/t coke, electricity of the same plant (Figure 5.11)
EXH_DP = 15.0  # kPa, D-008, ASSUMED
EXH_ETA = 0.70  # isentropic, D-008, ASSUMED
H_VAP = 2442.0  # kJ/kg water at 298.15 K
CP_W = 4.18  # kJ/(kg K), liquid water

_COND = {s.name: s for s in ct.Species.list_from_file("nasa_condensed.yaml")}
_GAS = {s.name: s for s in ct.Species.list_from_file("nasa_gas.yaml")}
NAME = {"H2": "H2", "O2": "O2", "N2": "N2", "AR": "Ar", "NB": "N2", "H2O": "H2O", "CH4": "CH4", "C2H4": "C2H4",
        "C2H6": "C2H6", "CO": "CO", "CO2": "CO2", "H2S": "H2S", "NH3": "NH3", "BZ": "C6H6",
        "TAR": "C10H8,naphthale", "SO2": "SO2"}
ELEMENTS = {"C": {"C": 1}, "S": {"S": 1}, "ASH": {}, "H2": {"H": 2}, "O2": {"O": 2}, "N2": {"N": 2}, "NB": {"N": 2},
            "AR": {}, "H2O": {"H": 2, "O": 1}, "CH4": {"C": 1, "H": 4}, "C2H4": {"C": 2, "H": 4},
            "C2H6": {"C": 2, "H": 6}, "CO": {"C": 1, "O": 1}, "CO2": {"C": 1, "O": 2},
            "H2S": {"H": 2, "S": 1}, "NH3": {"N": 1, "H": 3}, "BZ": {"C": 6, "H": 6},
            "TAR": {"C": 10, "H": 8}, "SO2": {"S": 1, "O": 2}}
AW = {"C": 12.011, "H": 1.008, "O": 15.999, "N": 14.007, "S": 32.06}


def h(cid: str, t: float) -> float:
    """kJ/kmol with the formation enthalpy at 298.15 K."""
    if cid == "C":
        sp = _COND["C(gr)"]
    elif cid == "S":
        return 22.6 * (t - T0)  # solid sulfur's heat capacity, also for the sulfur bound in coke
    elif cid == "ASH":
        sp = _COND["SiO2(Lqz)" if t < 847.0 else "SiO2(hqz)"]
    else:
        sp = _GAS[NAME[cid]]
    return sp.thermo.h(t) / 1000.0


def sensible(flows: dict[str, float], t: float) -> float:
    """kW above 298.15 K for kmol/h, water as vapour."""
    return sum(n * (h(c, t) - h(c, T0)) for c, n in flows.items()) / 3600.0


def lhv(cid: str) -> float:
    """kJ/kmol at 298.15 K: burnt to CO2, water vapour, N2 and SO2."""
    e = ELEMENTS[cid]
    if cid == "ASH" or not e:
        return 0.0
    c, hy, s, o = (e.get(k, 0) for k in "CHSO")
    o2 = c + hy / 4 + s - o / 2
    return h(cid, T0) + o2 * h("O2", T0) - c * h("CO2", T0) - hy / 2 * h("H2O", T0) - s * h("SO2", T0)


def lhv_kw(flows: dict[str, float]) -> float:
    return sum(n * lhv(c) for c, n in flows.items()) / 3600.0


def load():
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    return (fs, {c["id"]: c["molar_mass"] for c in mat["components"]},
            {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"},
            {s["id"]: s for s in fs["specs"]})


def kmol(stream, mw) -> dict[str, float]:
    st = stream["state"]["design"]
    flow, x = st["flow"]["value"], st["composition"]["values"]
    if st["composition"]["basis"] == "mole_fraction":
        mean = sum(x[c] * mw[c] for c in x)
        return {c: flow / mean * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / mw[c] for c in x if x[c] > 0}


def row(name: str, value: float, unit: str, low: float, high: float, source: str) -> None:
    where = "inside" if low <= value <= high else "OUTSIDE"
    print(f"  {name:34s} {value:9.2f} {unit:12s} {low:g} to {high:g} ({source}): {where}")


def main() -> None:
    fs, mw, s, specs = load()
    f = {k: kmol(v, mw) for k, v in s.items()}
    kg = {k: v["state"]["design"]["flow"]["value"] for k, v in s.items()}
    t = {k: v["state"]["design"]["temperature"]["value"] for k, v in s.items()}
    m = {k: {c: n * mw[c] for c, n in v.items()} for k, v in f.items()}
    coke = kg["S8"] / 1000.0  # t/h dry coke
    dry_coal = kg["S1"] - m["S1"]["H2O"]
    per_t = 3.6 / coke  # kW -> MJ per t of coke

    # ---------------------------------------------------------------- oven heat (D-007)
    h_coke = sensible(f["S4"], t["S4"])
    h_gas = sensible(f["S3"], t["S3"])
    h_moist = m["S1"]["H2O"] * H_VAP / 3600.0
    surface = SURFACE / per_t
    q1 = h_coke + h_gas + h_moist + surface
    lhv_gas = lhv_kw(f["S20"]) / kg["S20"]  # kW per kg/h of clean gas
    flue_loss = sensible(f["S23"], t["S23"])
    fuel = q1 + flue_loss
    s21 = fuel / lhv_gas
    old = specs["underfiring"]["target"]["value"]
    print(f"oven heat, MJ/t coke: hot coke {h_coke * per_t:.0f}, raw gas and vapours {h_gas * per_t:.0f}, moisture "
          f"evaporated {h_moist * per_t:.0f}, surface {SURFACE:.0f}; Q1 {q1 * per_t:.0f}; waste gas {flue_loss * per_t:.0f}; "
          f"underfiring {fuel * per_t:.0f}")
    print(f"  heat of the products {(h_coke + h_gas + h_moist) * 3600 / kg['S1']:.0f} kJ/kg coal charged (Sciazko et al. "
          f"2020: about 1900)")
    print(f"  spec underfiring: {s21:.1f} kg/h (target {old:g}, change {s21 - old:+.1f}); {kg['S21'] / kg['S20'] * 100:.1f} % of the clean gas")

    # ---------------------------------------------------------------- quenching (D-005)
    h_quench = h_coke - sensible({c: n for c, n in f["S8"].items()}, t["S8"])
    burnt = f["S9"].get("CO2", 0.0) * lhv("C") / 3600.0
    water = (h_quench + burnt) * 3600.0 / (H_VAP + CP_W * (T0 - t["S6"]) + 1.88 * (t["S9"] - T0))
    ratio = water / kg["S4"]
    print(f"quench water evaporated {water / kg['S8']:.3f} t/t coke; spec quench-water: {ratio:.4f} (target "
          f"{specs['quench-water']['target']['value']}, change {ratio - specs['quench-water']['target']['value']:+.4f}); coke burnt at "
          f"pushing {f['S9'].get('CO2', 0.0) * mw['C'] / coke:.2f} kg C/t coke, CO2 {m['S9']['CO2'] / kg['S1'] * 1000:.2f} kg/t coal charged")

    # ---------------------------------------------------------------- utilities (D-008)
    exhaust = f["S13"]
    n = sum(exhaust.values())
    p2 = n / 3600.0 * R * t["S13"] * 3.5 * (((101.325 + EXH_DP) / 101.325) ** (1 / 3.5) - 1) / EXH_ETA
    p1 = ELECTRICITY / per_t - p2
    q2 = h_gas + m["S3"]["H2O"] * H_VAP / 3600.0 + p2
    q3 = STEAM / per_t
    claus = lhv_kw(f["S14"]) - lhv_kw(f["S17"]) + m["S19"]["H2O"] * H_VAP / 3600.0
    q4 = q3 + claus

    # ---------------------------------------------------------------- closure
    feeds, products = ("S1", "S5", "S6", "S16", "S22"), ("S8", "S28", "S11", "S26", "S18", "S25", "S23", "S9")
    total_in, total_out = sum(kg[k] for k in feeds), sum(kg[k] for k in products)
    print(f"mass: in {total_in:.1f}, out {total_out:.1f} kg/h ({(total_out / total_in - 1) * 100:+.4f} %)")
    worst = abs(total_out / total_in - 1)
    for el, aw in AW.items():
        a = sum(n * ELEMENTS[c].get(el, 0) for k in feeds for c, n in f[k].items()) * aw / coke
        b = sum(n * ELEMENTS[c].get(el, 0) for k in products for c, n in f[k].items()) * aw / coke
        worst = max(worst, abs(b / a - 1))
        coal = sum(n * ELEMENTS[c].get(el, 0) for c, n in f["S1"].items()) * aw / coke
        print(f"  {el}: in {a:9.3f} (coal {coal:8.3f}), out {b:9.3f} kg/t coke ({(b / a - 1) * 100:+.4f} %)")
    a, b = m["S1"]["ASH"] / coke, m["S8"]["ASH"] / coke
    worst = max(worst, abs(b / a - 1))
    print(f"  ash: in {a:.3f}, out {b:.3f} kg/t coke ({(b / a - 1) * 100:+.4f} %)")
    if worst > 1e-3:
        raise SystemExit(f"balance does not close: {worst:.2e}")
    carbon = {k: sum(n * ELEMENTS[c].get("C", 0) for c, n in f[k].items()) * AW["C"] / coke for k in products}
    print("  carbon out, kg/t coke: " + ", ".join(f"{k} {v:.1f}" for k, v in carbon.items() if v > 0))

    # ---------------------------------------------------------------- products (D-004, D-009)
    c8 = {c: v / kg["S8"] * 100 for c, v in m["S8"].items()}
    print("coke wt% dry: " + ", ".join(f"{c} {v:.2f}" for c, v in c8.items()) + f"; LHV {lhv_kw(f['S8']) * 3.6 / coke / 1000:.2f} MJ/kg")
    def nm3(k): return sum(n for c, n in f[k].items() if c != "H2O") * VM
    def vol(k):
        tot = sum(n for c, n in f[k].items() if c != "H2O")
        return {c: n / tot * 100 for c, n in f[k].items() if c != "H2O"}
    raw = {c: n for c, n in f["S3"].items() if c not in ("H2O", "TAR")}
    vraw = sum(raw.values()) * VM
    pr = {c: n * VM / vraw * 100 for c, n in raw.items()}
    print("raw gas (dry, tar-free) vol%: " + ", ".join(f"{c} {v:.2f}" for c, v in pr.items()))
    print("clean gas vol%: " + ", ".join(f"{c} {v:.3f}" for c, v in vol("S20").items())
          + f"; density {kg['S20'] / nm3('S20'):.3f} kg/Nm3; LHV {lhv_gas * 3600 / 1000:.2f} MJ/kg; H2S {m['S20']['H2S'] / nm3('S20') * 1e6:.0f} mg/Nm3; "
          f"CO2 when burnt {sum(n * ELEMENTS[c].get('C', 0) for c, n in f['S20'].items()) * mw['CO2'] / (lhv_kw(f['S20']) * 3.6) * 1000:.1f} kg/GJ")
    print("against the Iron and Steel BREF:")
    row("dry coal", dry_coal / coke, "kg/t coke", 1220, 1350, "Table 5.2")
    row("raw gas yield", vraw / dry_coal * 1000, "Nm3/t coal", 280, 450, "Table 5.1")
    row("raw gas LHV", lhv_kw(raw) * 3.6 / vraw, "MJ/Nm3", 17.4, 20, "Table 5.1")
    row("raw gas density", sum(n * mw[c] for c, n in raw.items()) / vraw, "kg/Nm3", 0.42, 0.65, "Table 5.1")
    for c, lo, hi in (("H2", 39, 65), ("CH4", 20, 42), ("CO", 4, 7), ("CO2", 1, 3)):
        row(f"raw gas {c}", pr[c], "vol%", lo, hi, "Table 5.1")
    row("raw gas C2H4 + C2H6", pr["C2H4"] + pr["C2H6"], "vol%", 2, 8.5, "Table 5.1")
    for c, lo, hi in (("H2S", 4, 12), ("BZ", 20, 30), ("NH3", 6, 8)):
        row(f"raw gas {c}", raw[c] * mw[c] / vraw * 1000, "g/Nm3", lo, hi, "Table 5.1")
    row("clean gas yield", nm3("S20") / coke, "Nm3/t coke", 360, 518, "Table 5.2")
    row("clean gas LHV", lhv_kw(f["S20"]) * 3.6 / nm3("S20"), "MJ/Nm3", 17, 18, "Table 5.2")
    row("clean gas energy", lhv_kw(f["S20"]) * per_t, "MJ/t coke", 7200, 9000, "Table 5.2")
    row("tar", kg["S11"] / coke, "kg/t coke", 26, 48, "Table 5.2")
    row("crude benzole", kg["S26"] / coke, "kg/t coke", 9.1, 14, "Table 5.2")
    row("sulfur", kg["S18"] / coke, "kg/t coke", 0.9, 2, "Table 5.2")
    row("underfiring", fuel * per_t, "MJ/t coke", 3200, 3900, "Table 5.2")
    row("electricity", ELECTRICITY, "MJ/t coke", 20, 230, "Table 5.2")
    row("steam", STEAM, "MJ/t coke", 60, 800, "Table 5.2")
    row("quench water evaporated", kg["S6"] / coke / 1000, "m3/t coke", 0.5, 1, "Table 5.2")
    row("waste water", kg["S25"] / coke / 1000, "m3/t coke", 0.1, 0.5, "Table 5.2")
    pyro = (m["S3"]["H2O"] - m["S1"]["H2O"]) / dry_coal * 100
    row("water of pyrolysis", pyro, "% dry coal", 3, 5, "section 5.1.5")
    dry_flue = sum(n for c, n in f["S23"].items() if c != "H2O") * VM
    o2 = f["S23"]["O2"] * VM / dry_flue * 100
    row("waste gas, dry", dry_flue / coke, "Nm3/t coke", 1000, 1700, "Table 5.2 note 5")
    at5 = dry_flue * (21 - o2) / 16
    row("SO2 in the stack, 5 % O2", m["S23"]["SO2"] / at5 * 1e6, "mg/Nm3", 111, 157, "Table 5.5")
    row("SO2 of the underfiring", m["S23"]["SO2"] / coke * 1000, "g/t coke", 80, 900, "Table 5.2, all sources")
    co2 = {"underfiring": m["S23"]["CO2"] / coke, "pushing": m["S9"]["CO2"] / coke}
    row("CO2, underfiring + pushing", sum(co2.values()), "kg/t coke", 160, 860, "Table 5.2")
    print(f"  CO2: underfiring {co2['underfiring']:.1f}, pushing {co2['pushing']:.1f} kg/t coke; per t of coal charged "
          f"{m['S23']['CO2'] / kg['S1'] * 1000:.0f} kg (AP-42 Table 12.2-16, coke oven gas: 143)")

    # ---------------------------------------------------------------- energy (D-010)
    e = {k: lhv_kw(f[k]) * per_t for k in ("S8", "S28", "S21", "S11", "S26", "S18")}
    coal = dry_coal * COAL_LHV / 3600.0 * per_t
    e_in = coal + STEAM + ELECTRICITY
    losses = {"hot coke, to the plume": h_coke * per_t, "raw gas cooling, sensible": h_gas * per_t, "coal moisture, evaporated": h_moist * per_t,
              "surface": SURFACE, "waste gas": flue_loss * per_t, "steam and power": STEAM + ELECTRICITY,
              "Claus and coke burnt": (claus - m["S19"]["H2O"] * H_VAP / 3600.0 + burnt) * per_t}
    out = sum(e[k] for k in ("S8", "S28", "S11", "S26", "S18")) + sum(losses.values())
    print(f"energy, MJ/t coke on LHV: in coal {coal:.0f}, steam {STEAM:.0f}, electricity {ELECTRICITY:.0f} = {e_in:.0f}")
    print(f"  out coke {e['S8']:.0f}, exported gas {e['S28']:.0f}, tar {e['S11']:.0f}, benzole {e['S26']:.0f}, sulfur {e['S18']:.0f}, losses "
          f"{sum(losses.values()):.0f} (" + ", ".join(f"{k} {v:.0f}" for k, v in losses.items()) + f") = {out:.0f}")
    print(f"  not accounted for: {e_in - out:.0f} MJ/t ({(e_in - out) / e_in * 100:.1f} %); internal: underfiring gas {e['S21']:.0f}")

    # ---------------------------------------------------------------- allocation (D-011)
    share = {k: e[k] for k in ("S8", "S28", "S11", "S26", "S18")}
    tot = sum(share.values())
    names = {"S8": "COKE", "S28": "COG", "S11": "TARP", "S26": "BENZ", "S18": "SULF"}
    print("LHV kJ/kg: " + ", ".join(f"{names[k]} {lhv_kw(f[k]) * 3600 / kg[k]:.0f}" for k in share))
    print("energy shares: " + ", ".join(f"{names[k]} {v / tot:.4f}" for k, v in share.items())
          + f"; coke {e['S8'] / (tot + e['S21']):.4f} if the underfiring gas counted as a product")
    mass = {k: kg[k] for k in share}
    print("mass shares: " + ", ".join(f"{names[k]} {v / sum(mass.values()):.4f}" for k, v in mass.items()))

    result = {k: {"duty": round(v, 1)} for k, v in
              {"Q1": q1, "Q2": q2, "Q3": q3, "Q4": q4, "P1": p1, "P2": p2}.items()}
    for k, v in result.items():
        print(k, v)
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": result}}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
