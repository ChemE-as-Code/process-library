# check-script: DESIGN.md D-014
"""Pressure drop of the hydrogen recycle loop of aniline-1 (DESIGN.md D-014).

Run with `cheme run scripts/loop_pressure_drop.py` (thermo and fluids are in cheme's
interpreter). Reads the stream temperatures, flows and compositions of the loop from
process/flowsheet.yaml, calculates the pressure drop of every item of the loop from the
separator V-101 back to the circulator discharge, and prints the loop pressures that
scripts/aniline_balance.py uses (its dict `P`, rounded to 1 kPa), with a sensitivity to the
two choices that matter most (tube velocity, bed depth). Nothing is written.

Method (a concept estimate, not a hydraulic design):
- gas properties: ideal-gas density; viscosity, thermal conductivity and heat capacity of the
  components from thermo (SRC-4) as low-pressure gas, mixed by Wilke's rule (viscosity) and the
  Mason-Saxena form of it (conductivity); condensables in the gas taken as vapour;
- R-101 catalyst bed: Ergun equation (fluids.packed_bed.Ergun) for particles of 1.6 mm mean
  diameter (US 2008/0234518 A1 examples 1 and 3, SRC-1), taken as spheres (sphericity 1),
  ASSUMED: SRC-1 allows any grain shape; a solid non-spherical grain of the same size would raise
  the drop, the hollow shapes SRC-1 prefers (rings, saddles) would lower it through a higher
  voidage. Bed depth 0.5 m (inside SRC-1's most preferred depth, 30-60 cm); bed volume from
  SRC-1 example 3's loading of about 1.5 g nitrobenzene per g catalyst and hour (the Pd-V-Pb
  catalyst and loading of D-003 and D-011) at a bulk density of 1.0 kg/l, ASSUMED (SRC-1 gives
  9 g Pd per litre as about 0.9 mass %); voidage 0.38 (random spheres, ASSUMED); SRC-1 places an
  inert bed of particles 1.5-100 times the catalyst size ahead of the catalyst in the flow
  direction, and its example 1 has inert layers on both sides: 0.1 m of 6 mm spheres ahead of and
  behind the catalyst, ASSUMED;
- gas sides of the shell-and-tube exchangers E-102, E-103 and E-104: the tube count follows from
  an ASSUMED tube inlet velocity (base 30 m/s; 20 and 40 m/s as the sensitivity) in 25.4 x 2.1 mm
  tubes; the tube length follows from the duty, the log-mean temperature difference and an
  overall coefficient from Dittus-Boelter on the gas side, an ASSUMED coefficient on the other
  side and an ASSUMED fouling resistance; pressure drop = Darcy friction (fluids.friction_factor,
  drawn tube) over that length plus 1.5 velocity heads (entry and exit) per 6.1 m pass at the
  mean density. A bundle shorter than one 6.1 m pass is lengthened to one full pass and the extra
  area accepted (a buildable bundle: the duty alone would give E-103 tubes of 0.9 m and E-104
  tubes of 3.3 m at the base velocity). The shell side of E-102 (recycle gas) is ASSUMED at twice the tube-side value at
  the same velocity (baffled cross flow), and the condensing gas in E-104 at 1.5 times its
  gas-only value;
- vessels and lines: ASSUMED velocity heads at the 20 m/s gas line velocity of D-010: 4 per line
  segment (nozzles, bends, a valve or flow element), 3 for the spray evaporator V-102, 5 for
  the reactor inlet distributor and outlet collector, 5 for the separator V-101 (inlet device,
  mesh pad, outlet). Every loop line has its 4 heads: PG-111 (S10, E-104 -> V-101, two-phase:
  the separator gas density raised by the two-phase factor 1.5), the suction run PG-112/PG-113/
  PG-104 (S13 -> S3) as one segment, and PG-105 to PG-110 (S4 to S9) one each;
- an ASSUMED allowance of 25 % on the calculated total for fouling, catalyst ageing between
  regenerations and flow control, shared over the items in proportion to their drops.
"""
import math
from pathlib import Path

import yaml
from fluids import friction_factor
from fluids.packed_bed import Ergun
from thermo import Chemical

R = 8.314462618
NAMES = {"NB": "nitrobenzene", "ANL": "aniline", "H2O": "water", "H2": "hydrogen", "N2": "nitrogen",
         "C6H6": "benzene", "DPA": "diphenylamine", "NH3": "ammonia"}
MW = {"NB": 123.11, "ANL": 93.126, "H2O": 18.015, "H2": 2.0159, "N2": 28.013, "C6H6": 78.112,
      "DPA": 169.22, "NH3": 17.031}
_C = {}

# ---------------------------------------------------------------- design choices
P_SEP = 410.0          # kPa(a), separator V-101 (D-007, unchanged)
U_LINE = 20.0          # m/s, gas lines and vessel nozzles (D-010), ASSUMED
U_TUBE = 30.0          # m/s, exchanger tube inlet velocity, ASSUMED (sensitivity 20 and 40)
DO, DI, L_PASS = 0.0254, 0.0212, 6.1   # tube OD, ID, length per pass (m), ASSUMED
ROUGH = 1.5e-6         # m, drawn tube
K_SEGMENT, K_V102, K_R101, K_V101 = 4.0, 3.0, 5.0, 5.0   # velocity heads, ASSUMED
K_PASS = 1.5           # tube entry + exit per pass
SHELL_FACTOR, TWO_PHASE_FACTOR = 2.0, 1.5
H_E103, H_E104 = 5000.0, 3000.0   # W/(m2 K): boiling water, cooling water; ASSUMED
FOULING = 0.0004       # m2 K/W, both sides together, ASSUMED
T_CW_IN, T_CW_OUT = 298.15, 308.15   # D-009
T_STEAM = 471.4        # K, saturation at 1500 kPa(a) (D-009)
DP_CAT, EPS, BED = 1.6e-3, 0.38, 0.5     # m (SRC-1 mean diameter; spheres ASSUMED); voidage ASSUMED; m (SRC-1 30-60 cm)
LOAD = 1.5             # kg NB per kg catalyst and hour (SRC-1 example 3, as D-011)
RHO_BULK = 1.0         # kg catalyst per litre of bed, ASSUMED (SRC-1: 9 g Pd/l is about 0.9 mass %)
DP_INERT, EPS_INERT, L_INERT = 6.0e-3, 0.40, 0.1   # ASSUMED
ALLOWANCE = 0.25

fs = yaml.safe_load(Path("process/flowsheet.yaml").read_text())
ST = {s["id"]: s["state"]["design"] for s in fs["streams"]
      if "state" in s and "composition" in s["state"]["design"]}
DUTY = {s["id"]: s["state"]["design"]["duty"]["value"] for s in fs["streams"] if s.get("kind") == "energy"}


def chem(c):
    if c not in _C:
        _C[c] = Chemical(NAMES[c])
    return _C[c]


def T(sid):
    return ST[sid]["temperature"]["value"]


def gas(sid, temp=None):
    """Molar mass, mass flow (kg/s), viscosity (Pa s), conductivity (W/m K), cp (J/kg K) at temp."""
    s = ST[sid]
    y = {c: v for c, v in s["composition"]["values"].items() if v > 0}
    temp = temp or T(sid)
    m = sum(y[c] * MW[c] for c in y)
    mu = {c: chem(c).ViscosityGas.T_dependent_property(temp) for c in y}
    k = {c: chem(c).ThermalConductivityGas.T_dependent_property(temp) for c in y}
    cp = sum(y[c] * chem(c).HeatCapacityGas(temp) for c in y) / m * 1000.0

    def phi(i, j):
        return (1 + (mu[i] / mu[j]) ** 0.5 * (MW[j] / MW[i]) ** 0.25) ** 2 / (8 * (1 + MW[i] / MW[j])) ** 0.5

    mu_m = sum(y[i] * mu[i] / sum(y[j] * phi(i, j) for j in y) for i in y)
    k_m = sum(y[i] * k[i] / sum(y[j] * phi(i, j) for j in y) for i in y)
    return {"M": m, "w": s["flow"]["value"] / 3600.0, "mu": mu_m, "k": k_m, "cp": cp, "T": temp}


def rho(g, p):  # kg/m3, p in kPa
    return p * g["M"] / (R * g["T"])


def heads(g, p, k):  # Pa, k velocity heads at the line velocity
    return k * 0.5 * rho(g, p) * U_LINE ** 2


def lmtd(dt1, dt2):
    return dt1 if abs(dt1 - dt2) < 1e-9 else (dt1 - dt2) / math.log(dt1 / dt2)


def exchanger(sid_in, sid_out, p_out, duty_kw, dtlm, h_other, u_tube, factor=1.0):
    """Gas-side pressure drop (Pa) of a shell-and-tube exchanger with the gas in the tubes."""
    gi, go = gas(sid_in), gas(sid_out)
    gm = gas(sid_in, 0.5 * (gi["T"] + go["T"]))
    p_in = p_out + 10.0
    for _ in range(8):
        g_mass = rho(gi, p_in) * u_tube                   # kg/(m2 s)
        n = gi["w"] / g_mass / (math.pi * DI ** 2 / 4)
        r_m = rho(gm, 0.5 * (p_in + p_out))
        re = g_mass * DI / gm["mu"]
        pr = gm["cp"] * gm["mu"] / gm["k"]
        h_g = 0.023 * re ** 0.8 * pr ** 0.4 * gm["k"] / DI
        u_all = 1.0 / (DO / DI / h_g + 1.0 / h_other + FOULING)
        area = duty_kw * 1000.0 / (u_all * dtlm)
        length = area / (n * math.pi * DO)
        if length < L_PASS:                               # at least one full pass (buildable)
            length = L_PASS
            area = n * math.pi * DO * length
        passes = max(1, math.ceil(length / L_PASS))
        dp = factor * (friction_factor(Re=re, eD=ROUGH / DI) * length / DI + K_PASS * passes) \
            * 0.5 * g_mass ** 2 / r_m
        p_in = p_out + dp / 1000.0
    return dp, {"tubes": round(n), "tube_length_m": round(length, 1), "area_m2": round(area),
                "U_W_m2K": round(u_all), "h_gas": round(h_g)}


# duties: E-104 from the flowsheet (Q8); E-102 from the cold side S4 -> S5 and E-103 from S7 -> S8,
# both mean-cp estimates within 0.1 % of scripts/aniline_balance.py's enthalpy balances
Q104 = DUTY["Q8"]
Q102 = gas("S4")["w"] * gas("S4", 0.5 * (T("S4") + T("S5")))["cp"] * (T("S5") - T("S4")) / 1000.0
Q103 = gas("S7")["w"] * gas("S7", 0.5 * (T("S7") + T("S8")))["cp"] * (T("S7") - T("S8")) / 1000.0
LM102 = lmtd(T("S8") - T("S5"), T("S9") - T("S4"))


def loop(u_tube=U_TUBE, bed=BED):
    """Item pressure drops (Pa) and the loop pressures (kPa(a)) without the allowance."""
    rows, p = [], {}
    dp = heads(gas("S13"), P_SEP, K_V101 + K_SEGMENT)
    rows.append(("V-101 separator and suction line PG-112/113/104 (S13 -> S3)", "S3", dp, ""))
    p["S3"] = P_SEP - dp / 1000.0
    # PG-111, E-104 -> V-101, two-phase: the separator gas at the line velocity, times 1.5
    dp = heads(gas("S13"), P_SEP, K_SEGMENT) * TWO_PHASE_FACTOR
    rows.append(("line PG-111, two-phase (S10)", "S10", dp, ""))
    p["S10"] = P_SEP + dp / 1000.0
    dp, info = exchanger("S9", "S11", p["S10"], Q104, lmtd(T("S9") - T_CW_OUT, T("S10") - T_CW_IN),
                         H_E104, u_tube, TWO_PHASE_FACTOR)
    dp += heads(gas("S9"), p["S10"], K_SEGMENT)
    rows.append(("E-104 cooler-condenser, tube side, and line (S9 -> S10)", "S9", dp, info))
    p["S9"] = p["S10"] + dp / 1000.0
    # gas on both sides of E-102: the tube-side coefficient (first pass with an infinite outer
    # coefficient) is taken for the shell side too
    h_t = exchanger("S8", "S9", p["S9"], Q102, LM102, 1e9, u_tube)[1]["h_gas"]
    dp, info = exchanger("S8", "S9", p["S9"], Q102, LM102, h_t, u_tube)
    dp += heads(gas("S8"), p["S9"], K_SEGMENT)
    rows.append(("E-102 feed/effluent exchanger, hot tube side, and line (S8 -> S9)", "S8", dp, info))
    p["S8"] = p["S9"] + dp / 1000.0
    dp, info = exchanger("S7", "S8", p["S8"], Q103, lmtd(T("S7") - T_STEAM, T("S8") - T_STEAM),
                         H_E103, u_tube)
    dp += heads(gas("S7"), p["S8"], K_SEGMENT)
    rows.append(("E-103 steam generator, tube side, and line (S7 -> S8)", "S7", dp, info))
    p["S7"] = p["S8"] + dp / 1000.0
    v_cat = ST["S1"]["flow"]["value"] / LOAD / RHO_BULK / 1000.0       # m3
    area = v_cat / bed
    gi, go = gas("S6"), gas("S7")
    gm = gas("S6", 0.5 * (gi["T"] + go["T"]))
    gm["M"] = 0.5 * (gi["M"] + go["M"])
    p_in = p["S7"] + 10.0
    for _ in range(8):
        r_m = rho(gm, 0.5 * (p_in + p["S7"]))
        vs = gi["w"] / r_m / area
        dp_bed = Ergun(dp=DP_CAT, voidage=EPS, vs=vs, rho=r_m, mu=gm["mu"], L=bed)
        dp_inert = 2 * Ergun(dp=DP_INERT, voidage=EPS_INERT, vs=vs, rho=r_m, mu=gm["mu"], L=L_INERT)
        dp_int = heads(gi, p_in, K_R101)
        p_in = p["S7"] + (dp_bed + dp_inert + dp_int) / 1000.0
    rows.append(("R-101 catalyst bed, Ergun (S6 -> S7)", None, dp_bed,
                 {"bed_m3": round(v_cat, 1), "area_m2": round(area, 1),
                  "one_bed_diameter_m": round((4 * area / math.pi) ** 0.5, 1), "vs_m_s": round(vs, 2)}))
    rows.append(("R-101 inert layers", None, dp_inert, ""))
    rows.append(("R-101 distributor, collector and nozzles", None, dp_int, ""))
    dp = heads(gi, p_in, K_SEGMENT)
    rows.append(("line PG-107 (S6, V-102 -> R-101)", "S6", dp, ""))
    p["S6"] = p_in + dp / 1000.0
    dp = heads(gas("S5"), p["S6"], K_V102 + K_SEGMENT)
    rows.append(("V-102 spray evaporator and line (S5 -> S6)", "S5", dp, ""))
    p["S5"] = p["S6"] + dp / 1000.0
    dp, info = exchanger("S4", "S5", p["S5"], Q102, LM102, h_t, u_tube, SHELL_FACTOR)
    dp += heads(gas("S4"), p["S5"], K_SEGMENT)
    rows.append(("E-102 cold shell side and discharge line (S4 -> S5)", "S4", dp, info))
    p["S4"] = p["S5"] + dp / 1000.0
    return rows, p


rows, p = loop()
calc = p["S4"] - p["S3"]
print(f"{'item':68s} {'kPa':>6s}  details")
for name, _, dp, info in rows:
    print(f"{name:68s} {dp / 1000:6.2f}  {info}")
print(f"{'calculated loop pressure drop':68s} {calc:6.2f}")
print(f"{'with the 25 % allowance':68s} {calc * (1 + ALLOWANCE):6.2f}")
# the separator pressure stays; every drop is raised by the allowance
design = {sid: round(P_SEP + (v - P_SEP) * (1 + ALLOWANCE)) for sid, v in p.items()}
print("loop pressures for scripts/aniline_balance.py, kPa(a):", dict(sorted(design.items(), key=lambda kv: kv[1])))
print(f"duties used: E-102 {Q102:.0f} kW and E-103 {Q103:.0f} kW (own mean-cp estimates; the flowsheet's\n"
      f"  duties are aniline_balance.py's), E-104 {Q104:.0f} kW (flowsheet Q8)")
print("sensitivity, loop pressure drop with the allowance (kPa):")
for u, b in ((20.0, BED), (40.0, BED), (U_TUBE, 0.3), (U_TUBE, 0.6), (40.0, 0.6)):
    _, ps = loop(u, b)
    print(f"  tube velocity {u:4.0f} m/s, bed {b:.1f} m: {(ps['S4'] - ps['S3']) * (1 + ALLOWANCE):6.1f}")
