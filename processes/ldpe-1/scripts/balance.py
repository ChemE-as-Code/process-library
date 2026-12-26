"""Compression, reactor heat balance and drives of the high-pressure LDPE plant (DESIGN.md D-003 to D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml (four
design specifications, the recycles torn at S8). This script reads those streams and gives what
core does not calculate: temperatures behind compressors and valves, powers and cooling duties.

Properties. Ethylene (with its few per cent of ethane and propionaldehyde counted by mass as
ethylene) is calculated on the reference equation of state of Smukala, Span and Wagner (2000,
J. Phys. Chem. Ref. Data 29) as CoolProp implements it: valid to 300 MPa and 450 K; the reactor's
peaks and the hot separators above 450 K are extrapolated (L-2). The polymer's enthalpy is counted
from gaseous ethylene at 298.15 K: the heat of polymerisation to the solid, the solid's heating,
fusion, the melt's heating and the pressure term (v - T dv/dT) dP with the specific volume
relation of Azmi and Aziz (2017). Ideal mixing of polymer and gas.

The reactor (D-004): the feed is preheated to 423 K; at each of four peroxide injections the
mixture reacts adiabatically to a common peak temperature, then the jacket cools it to the next
injection (483 K) or to the outlet. The common peak is solved for the conversion of the flowsheet.

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import CoolProp.CoolProp as CP
import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
R = 8.314462618
FLUID = "Ethylene"
POLYMER = ("PEU", "PAEND")

# design choices (DESIGN.md D-003 to D-008), ASSUMED unless a source is named
T_CW = 313.15  # K, process side of the water-cooled intercoolers and coolers
P_INTER = 110000.0  # kPa, between the hyper compressor's stages (US 10,835,882 B2: 110 to 160 MPa)
ETA_PRIMARY, ETA_HYPER, ETA_BOOSTER = 0.82, 0.85, 0.80  # isentropic
ETA_DRIVE = 0.95  # motor, gear and crank gear
T_START = 423.15  # K, first injection (POL BREF: 140 degC with peroxides; US 9,908,954 B2: 120 to 220 degC)
T_REINJECT = 483.15  # K, before each further injection
ZONES = 4
T_CAP = 613.15  # K, 340 degC, the top of the POL BREF's operating window (Table 3.4)
TUBE_D = 0.080  # m, inner diameter (POL BREF: 25 to 100 mm)
A_SPECIFIC = 4.5  # m2 per t/h of feed (US 9,908,954 B2: 2 to 5.5)
T_JACKET = 453.15  # K, pressurised water at 180 degC (Azmi and Aziz 2017)
# polymer
DH_POL = -107600.0  # kJ/kmol (Ostrovskii 1969), gas to semicrystalline solid at 298.15 K
CP_SOLID, CP_MELT = 2.3, 2.6  # kJ/(kg K)
H_FUSION = 132.0  # kJ/kg: 45 % crystallinity of 293 kJ/kg for the crystal
T_MELT = 383.15  # K
# v = 0.949 + 4.988e-4 t cm3/g with t in degC (Azmi and Aziz 2017, Table 1), so v - T dv/dT in m3/t:
V_TERM = 0.949 - 4.988e-4 * 273.15
# finishing
CP_WATER = 4.18
EXTRUDER_KWH_T = 60.0  # POL BREF Table 12.8, EUR 3 per t at EUR 0.05 per kWh, without devolatilisation
SILO_VENT_KWH_T = 10.0  # POL BREF Table 12.8, EUR 0.5 per t
PELLETISER_KW = 300.0
CONVEYING_KWH_T = 10.0


def h(t: float, p: float) -> float:
    """kJ/kg of ethylene from the ideal gas at 298.15 K; p in kPa."""
    return CP.PropsSI("H", "T", t, "P", p * 1e3, FLUID) / 1e3 - H_REF


H_REF = CP.PropsSI("H", "T", T0, "P", 10.0, FLUID) / 1e3


def solve(f, lo: float, hi: float) -> float:
    """Root of a function that rises from lo to hi."""
    if f(lo) > 0 or f(hi) < 0:
        raise ValueError(f"no root between {lo} and {hi}")
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return 0.5 * (lo + hi)


def stage(t1: float, p1: float, p2: float, eta: float) -> tuple[float, float]:
    """Specific work (kJ/kg) and discharge temperature of one compressor stage."""
    s1 = CP.PropsSI("S", "T", t1, "P", p1 * 1e3, FLUID)
    ts = solve(lambda t: CP.PropsSI("S", "T", t, "P", p2 * 1e3, FLUID) - s1, 200.0, 700.0)
    w = (h(ts, p2) - h(t1, p1)) / eta
    return w, solve(lambda t: h(t, p2) - h(t1, p1) - w, 200.0, 700.0)


def compress(t1: float, pressures: list[float], eta: float) -> tuple[float, list[float]]:
    """Work of all stages with cooling to T_CW between them, and the discharge temperatures."""
    w, temps, t = 0.0, [], t1
    for p1, p2 in zip(pressures, pressures[1:]):
        wi, td = stage(t, p1, p2, eta)
        w, t = w + wi, T_CW
        temps.append(td)
    return w, temps


def ratios(p1: float, p2: float, n: int) -> list[float]:
    return [p1 * (p2 / p1) ** (i / n) for i in range(n + 1)]


def h_poly(t: float, p: float) -> float:
    """kJ/kg of molten polymer from gaseous ethylene at 298.15 K; p in kPa."""
    q = DH_POL / 28.054
    return q + CP_SOLID * (T_MELT - T0) + H_FUSION + CP_MELT * (t - T_MELT) + V_TERM * (p - 101.325) / 1e3


def cp_ig(comp: dict, t: float) -> float:
    """Sensible ideal-gas enthalpy from 298.15 K, kJ/kmol."""
    a = comp["ideal_gas"]["cp_R"]
    return R * sum(k / (i + 1) * (t ** (i + 1) - T0 ** (i + 1)) for i, k in enumerate(a))


def main() -> None:
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mats = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in mats["components"]}
    st = {s["id"]: s["state"]["design"] for s in fs["streams"] if s.get("kind") != "energy"}

    def kmol(sid: str) -> dict[str, float]:
        x = {c: v for c, v in st[sid]["composition"]["values"].items() if v > 0}
        total = st[sid]["flow"]["value"] / sum(v * comps[c]["molar_mass"] for c, v in x.items())
        return {c: total * v for c, v in x.items()}

    def split(sid: str) -> tuple[float, float]:
        """kg/s of polymer and of gas."""
        poly = sum(v * comps[c]["molar_mass"] for c, v in kmol(sid).items() if c in POLYMER)
        return poly / 3600.0, (st[sid]["flow"]["value"] - poly) / 3600.0

    def temp(sid: str) -> float:
        return st[sid]["temperature"]["value"]

    def pres(sid: str) -> float:
        return st[sid]["pressure"]["value"]

    def enthalpy(sid: str, t: float, p: float) -> float:
        """kW of a stream of melt and gas."""
        poly, gas = split(sid)
        return poly * h_poly(t, p) + (gas * h(t, p) if gas else 0.0)

    out: dict[str, dict] = {}

    def duty(name: str, value: float) -> None:
        out[name] = {"duty": round(value, 1)}

    product = st["S30"]["flow"]["value"] / 1000.0  # t/h

    # --- K-101: the suction mixture, two stages, intercooler and aftercooler
    m4 = split("S4")[1]
    m3 = split("S3")[1]
    h4 = ((m4 - m3) * h(temp("S1"), pres("S1")) + m3 * h(temp("S3"), pres("S3"))) / m4
    t4 = solve(lambda t: h(t, pres("S4")) - h4, 250.0, 400.0)
    out["S4"] = {"temperature": round(t4, 2)}
    w1, td1 = compress(t4, ratios(pres("S4"), pres("S5"), 2), ETA_PRIMARY)
    duty("P1", m4 * w1 / ETA_DRIVE)
    duty("Q1", m4 * (h4 + w1 - h(temp("S5"), pres("S5"))))

    # --- K-102: two stages with an intercooler
    m8 = split("S8")[1]
    w2, td2 = compress(temp("S8"), [pres("S8"), P_INTER, pres("S9")], ETA_HYPER)
    t9 = td2[-1]
    out["S9"] = {"temperature": round(t9, 2)}
    duty("P2", m8 * w2 / ETA_DRIVE)
    duty("Q2", m8 * (h(td2[0], P_INTER) - h(T_CW, P_INTER)))

    # --- R-101: four adiabatic peaks with jacket cooling between them
    poly10, gas10 = split("S10")
    p_in, p_out = pres("S9"), pres("S10")
    x_total = poly10 / m8  # kg polymer per kg feed

    def hmix(x: float, t: float, p: float) -> float:
        return (1 - x) * h(t, p) + x * h_poly(t, p)

    def zones(peak: float) -> tuple[float, list[dict]]:
        x, t, rows = 0.0, T_START, []
        for i in range(ZONES):
            p = p_in - (p_in - p_out) * i / ZONES
            x2 = solve(lambda y: hmix(x, t, p) - hmix(y, peak, p), x, 0.9)
            t2 = temp("S10") if i == ZONES - 1 else T_REINJECT
            p2 = p_in - (p_in - p_out) * (i + 1) / ZONES
            rows.append({"start": t, "x": x2 - x, "cooling": m8 * (hmix(x2, peak, p) - hmix(x2, t2, p2))})
            x, t = x2, t2
        return x, rows

    peak = solve(lambda t: zones(t)[0] - x_total, T_REINJECT + 5.0, 700.0)
    rows = zones(peak)[1]
    preheat = m8 * (h(T_START, p_in) - h(t9, p_in))
    q_zone = sum(r["cooling"] for r in rows)
    q_net = m8 * h(t9, p_in) - enthalpy("S10", temp("S10"), p_out)
    released = poly10 / 28.054 * -DH_POL
    residual = q_net - (q_zone - preheat)
    duty("Q3", q_net)
    rise = sum(peak - r["start"] for r in rows)
    print("reactor: feed %.1f t/h at %.0f MPa, %.1f degC; peaks %.1f degC (cap %.0f), polymer %.1f wt%%"
          % (m8 * 3.6, p_in / 1e3, t9 - 273.15, peak - 273.15, T_CAP - 273.15, 100 * x_total))
    for i, r in enumerate(rows, 1):
        print("  zone %d: from %.0f degC, %.1f %% of the feed converted, jacket %.0f kW"
              % (i, r["start"] - 273.15, 100 * r["x"], r["cooling"]))
    print("heat balance: %.0f kW released at 298 K; jackets %.0f kW, preheating %.0f kW, net %.0f kW; the gas and polymer take %.0f kW; residual %.2f kW (%.4f %% of the heat)"
          % (released, q_zone, preheat, q_net, released - q_net, residual, 100 * residual / released))
    print("adiabatic rise %.1f K per %% converted; the POL BREF's rule (0.075 %% per K, section 3.2.2.1) gives %.1f K and, with these peaks, %.1f %% converted"
          % (rise / (100 * x_total), 1 / 0.075, 0.075 * rise))
    if peak > T_CAP or abs(residual) > 1e-3 * released:
        raise SystemExit("the reactor's peak is above its cap or its heat balance is open")
    area = A_SPECIFIC * m8 * 3.6
    length = area / (math.pi * TUBE_D)
    rho = CP.PropsSI("D", "T", 520.0, "P", 0.5 * (p_in + p_out) * 1e3, FLUID)
    section = math.pi / 4 * TUBE_D**2
    lmtd = [((peak - T_JACKET) - (t2 - T_JACKET)) / math.log((peak - T_JACKET) / (t2 - T_JACKET))
            for t2 in [T_REINJECT] * (ZONES - 1) + [temp("S10")]]
    ua = sum(r["cooling"] / d for r, d in zip(rows, lmtd))
    print("tube: %.0f m2, %.0f m of %.0f mm, %.1f m3, %.0f kg/m3, %.1f m/s, %.0f s; mean coefficient needed %.0f W/(m2 K) if the whole wall cooled"
          % (area, length, TUBE_D * 1e3, section * length, rho, m8 / rho / section, section * length * rho / m8, 1000 * ua / area))
    duty("P3", q_zone / (4.4 * 20.0) / 885.0 * 1000.0 / 0.75 / ETA_DRIVE)  # kg/s of water at 180 degC, 1 MPa

    # --- let-down, product cooler, high-pressure separator gas
    h10 = enthalpy("S10", temp("S10"), p_out)
    t11 = solve(lambda t: enthalpy("S11", t, pres("S11")) - h10, 450.0, 750.0)
    out["S11"] = {"temperature": round(t11, 2)}
    duty("Q4", h10 - enthalpy("S12", temp("S12"), pres("S12")))
    m13 = split("S13")[1]
    duty("Q5", m13 * (h(temp("S13"), pres("S13")) - h(temp("S14"), pres("S14"))))
    duty("Q6", m13 * (h(temp("S14"), pres("S14")) - h(temp("S15"), pres("S15"))))

    # --- low-pressure separator, booster
    h17 = enthalpy("S17", temp("S17"), pres("S17"))
    t18 = solve(lambda t: enthalpy("S18", t, pres("S18")) - h17, 350.0, 650.0)
    for sid in ("S18", "S19", "S23"):
        out[sid] = {"temperature": round(t18, 2)}
    m19 = split("S19")[1]
    duty("Q7", m19 * (h(t18, pres("S19")) - h(temp("S20"), pres("S20"))))
    w4, td4 = compress(temp("S20"), ratios(pres("S20"), pres("S21"), 3), ETA_BOOSTER)
    duty("P4", m19 * w4 / ETA_DRIVE)
    duty("Q8", m19 * (h(temp("S20"), pres("S20")) + w4 - h(temp("S21"), pres("S21"))))

    # --- the whole monomer loop as one envelope: feeds and shaft work against the duties, the purge,
    # the wax and the melt; it uses no unit's own balance, so a wrong stream or duty shows here
    q = {k: v["duty"] for k, v in out.items() if "duty" in v}
    m1, m2 = st["S1"]["flow"]["value"] / 3600.0, st["S2"]["flow"]["value"] / 3600.0
    supply = (m1 + m2) * h(temp("S1"), pres("S1")) + ETA_DRIVE * (q["P1"] + q["P2"] + q["P4"])
    leave = (sum(q[f"Q{i}"] for i in range(1, 9)) + split("S22")[1] * h(temp("S22"), pres("S22"))
             + enthalpy("S16", temp("S15"), pres("S15")) + enthalpy("S23", t18, pres("S23")))
    print("monomer loop: %.0f kW supplied, %.0f kW leaving, residual %.1f kW (%.3f %% of the heat of polymerisation)"
          % (supply, leave, supply - leave, 100 * (supply - leave) / released))
    if abs(supply - leave) > 5e-3 * released:
        raise SystemExit("the monomer loop's energy balance is open")

    # --- finishing
    duty("P5", EXTRUDER_KWH_T * product + PELLETISER_KW)
    poly23 = split("S23")[0]
    dh_pellet = CP_MELT * (t18 - T_MELT) + H_FUSION + CP_SOLID * (T_MELT - temp("S26"))
    water = st["S25"]["flow"]["value"] / 3600.0 * CP_WATER * (temp("S28") - temp("S25"))
    duty("Q9", poly23 * dh_pellet + EXTRUDER_KWH_T * product * ETA_DRIVE - water)
    duty("P6", (SILO_VENT_KWH_T + CONVEYING_KWH_T) * product)

    # --- flare
    t24 = solve(lambda t: h(t, pres("S24")) - h(temp("S22"), pres("S22")), 200.0, 400.0)
    out["S24"] = {"temperature": round(t24, 2)}

    def h_ideal(n: dict[str, float], t: float, formation: bool) -> float:
        return sum(v * (cp_ig(comps[c], t) + (comps[c]["ideal_gas"]["dHf_298"] if formation else 0.0)) for c, v in n.items())

    h33 = h_ideal(kmol("S24"), t24, False) + h_ideal(kmol("S32"), temp("S32"), False)
    t33 = solve(lambda t: h_ideal(kmol("S33"), t, False) - h33, 200.0, 400.0)
    out["S33"] = {"temperature": round(t33, 2)}
    h33f = h_ideal(kmol("S33"), t33, True)
    out["S34"] = {"temperature": round(solve(lambda t: h_ideal(kmol("S34"), t, True) - h33f, 298.15, 2000.0), 1)}

    # --- summary
    for k, v in out.items():
        print(k, v)
    d = {k: v["duty"] for k, v in out.items() if "duty" in v}
    comp = d["P1"] + d["P2"] + d["P4"]
    elec = comp + d["P3"] + d["P5"] + d["P6"]
    cw = sum(v for k, v in d.items() if k.startswith("Q") and k != "Q5")
    print("discharge temperatures, degC: K-101 %s, K-102 %s, K-201 %s"
          % tuple([round(t - 273.15) for t in ts] for ts in (td1, td2, td4)))
    print("per t of pellets: electricity %.1f kWh = compression %.1f (primary %.1f, hyper %.1f, booster %.1f) + extrusion %.1f + jacket pumps %.1f + silos %.1f; cooling water %.1f kWh; LP steam exported %.1f kWh (%.3f GJ)"
          % (elec / product, comp / product, d["P1"] / product, d["P2"] / product, d["P4"] / product,
             d["P5"] / product, d["P3"] / product, d["P6"] / product, cw / product, d["Q5"] / product, d["Q5"] / product * 0.0036))
    n30 = kmol("S30")
    mass = sum(v * comps[c]["molar_mass"] for c, v in n30.items() if c in POLYMER)
    print("polymer: Mn %.0f g/mol; propionaldehyde %.2f mol%% of the reactor feed"
          % (mass / n30["PAEND"], 100 * kmol("S8")["PA"] / sum(kmol("S8").values())))
    # why no cubic equation: ethylene density and the hyper compressor's first-stage work on Peng-Robinson
    a, tr = 0.37464 + 1.54226 * 0.0866 - 0.26992 * 0.0866**2, T_CW / 282.35
    aa = 0.45724 * (R * 282.35) ** 2 / 5041.8 * (1 + a * (1 - math.sqrt(tr))) ** 2
    b = 0.0778 * R * 282.35 / 5041.8
    v = solve(lambda x: p_in - (-aa / (x * x + 2 * b * x - b * b) + R * T_CW / (x - b)), b * 1.0001, 1.0)
    rho_ref = CP.PropsSI("D", "T", T_CW, "P", p_in * 1e3, FLUID)
    print("ethylene at 313 K and 250 MPa: %.0f kg/m3 by the reference equation, %.0f by Peng-Robinson (%+.0f %%)"
          % (rho_ref, 28.054 / v, 100 * (28.054 / v / rho_ref - 1)))

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
