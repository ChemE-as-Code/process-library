"""What core cannot calculate in the ethyleneamines plant (DESIGN.md D-004 to D-009).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml: the
fresh ammonia and the make-up hydrogen (design specifications for the reactor feed), the
conversion step R101 with its selectivities, the component separators, the purge splitter and
the five recycles (tears S14, S19, S20, S23, S31). This script reads the streams propagate
wrote and gives what core has no model for (DESIGN.md L-1, L-2, L-4):

- the temperatures core does not derive: the adiabatic mixers M101 (with the pumps' work) and
  M102, the compressors' discharges, R101's adiabatic outlet, the feed side of the
  feed-effluent exchanger E-101, the hot side's outlet at an ASSUMED 20 K approach, and the
  bubble and dew points of the columns;
- every duty and power (kW): Q1 to Q18 and P1 to P6.

Property basis (DESIGN.md D-009, SRC-8), ASSUMED: enthalpies from a Peng-Robinson equation of
state (thermo 0.6.1: PRMIX with the ChemSep PR interaction parameters it ships, zero where none
is given, ideal-gas heat capacities of thermo's default correlations) plus the ideal-gas
formation enthalpies of `chemicals` 1.5.2, so that the reaction heat is in the stream
enthalpies; the high-pressure flashes V-101 and V-102 and the bubble and dew points of C-101 and
C-102 (ammonia above its critical temperature there) from the same equation of state; the
bubble and dew points of the ammonia-free columns C-103 and C-201 to C-205 from thermo's vapour
pressures and Raoult's law (Peng-Robinson without fitted parameters puts the amines' boiling
points 10-15 K off). HEP has no vapour pressure in thermo: a Clausius-Clapeyron line through its
normal boiling point (519.2 K, NIST Chemistry WebBook) with its heat of vaporization at 298 K
(ASSUMED).

It also prints checks that are not flowsheet values: the arithmetic from US 5 750 790 A's split
to R101's selectivities, the separators' splits from the flashes, the products' compositions and
the specific consumptions.

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml
from chemicals import Hfg
from thermo import CEOSGas, CEOSLiquid, ChemicalConstantsPackage, FlashVL, PRMIX, VaporPressure
from thermo.interaction_parameters import IPDB

ROOT = Path(__file__).resolve().parent.parent
R = 8.314462618  # J/(mol K)

ORDER = ["H2", "NH3", "H2O", "MEA", "EDA", "PIP", "DETA", "AEEA", "AEP", "HEP", "TETA"]

# design choices (DESIGN.md D-005 to D-009), ASSUMED
APPROACH_E101 = 20.0  # K, E-101's hot outlet above the cold inlet
REFLUX = {"C101": 0.5, "C103": 0.8, "C201": 1.5, "C202": 2.5, "C203": 0.8, "C204": 3.0, "C205": 4.0}
TOP_P = {"C103": 850.0, "C201": 110.0, "C202": 60.0, "C203": 20.0, "C204": 5.0, "C205": 1.5}
BOTTOM_P_C205 = 2.5  # kPa(a); its bottoms S36 are pumped to storage at 300 kPa(a)
ETA_PUMP = 0.65
ETA_COMPRESSOR = 0.75
ETA_DRIVE = 0.95
RHO = {"NH3": 600.0, "MEA": 1000.0}  # kg/m3 at the pump suctions (liquid ammonia near 310 K, MEA)
VACUUM_KW = {"C203": 40.0, "C204": 50.0, "C205": 60.0}
OTHER_PUMPS_KW = 80.0  # reflux, bottoms, recycle and rundown pumps
HEP_HVAP = 78800.0  # J/mol at 298 K (thermo 0.6.1, GHARAGHEIZI_HVAP_298), for its vapour pressure

# US 5 750 790 A, Example 41 (SRC-1): wt% of the amines formed; "others" (1.23) carried as TETA
SPLIT_WT = {"EDA": 70.86, "PIP": 5.73, "DETA": 10.50, "AEEA": 9.61, "AEP": 0.68, "HEP": 0.28,
            "TETA": 1.10 + 1.23}
MEA_PER = {"EDA": 1, "PIP": 2, "DETA": 2, "AEEA": 2, "AEP": 3, "HEP": 3, "TETA": 3}


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    return flowsheet, comps, streams


def kmol(stream, comps):
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        total = flow / mw
        return {c: total * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 0}


def state(stream, key):
    return stream["state"]["design"][key]["value"]


class Props:
    """Peng-Robinson enthalpies (kW at kmol/h) with the formation enthalpies, flashes, and
    Raoult bubble and dew points for the ammonia-free columns."""

    def __init__(self, comps):
        cas = [comps[c]["cas"] for c in ORDER]
        self.consts, props = ChemicalConstantsPackage.from_IDs(cas)
        kijs = IPDB.get_ip_asymmetric_matrix("ChemSep PR", self.consts.CASs, "kij")
        kw = dict(Tcs=self.consts.Tcs, Pcs=self.consts.Pcs, omegas=self.consts.omegas, kijs=kijs)
        gas = CEOSGas(PRMIX, kw, HeatCapacityGases=props.HeatCapacityGases)
        liq = CEOSLiquid(PRMIX, kw, HeatCapacityGases=props.HeatCapacityGases)
        self.flasher = FlashVL(self.consts, props, liquid=liq, gas=gas)
        self.hf = [Hfg(c) for c in cas]  # J/mol, ideal gas, 298.15 K
        self.vp = {}
        for c, k in zip(ORDER, cas):
            if c in ("H2", "NH3"):
                continue
            v = VaporPressure(CASRN=k)
            self.vp[c] = v if v.method else None

    def _z(self, n):
        tot = sum(n.values())
        return [n.get(c, 0.0) / tot for c in ORDER], tot

    def flash(self, n, t, p_kpa):
        z, _ = self._z(n)
        return self.flasher.flash(T=t, P=p_kpa * 1000.0, zs=z)

    def h(self, n, t, p_kpa):
        """kW of n (kmol/h) at t, p: Peng-Robinson enthalpy plus formation enthalpies."""
        z, tot = self._z(n)
        res = self.flasher.flash(T=t, P=p_kpa * 1000.0, zs=z)
        hf = sum(zi * h for zi, h in zip(z, self.hf))
        return tot * (res.H() + hf) / 3600.0

    def h_phase(self, n, t, p_kpa, vapour):
        """kW of n as all vapour or all liquid at t, p (the column condensers' latent heat)."""
        z, tot = self._z(n)
        phase = (self.flasher.gas if vapour else self.flasher.liquid).to(T=t, P=p_kpa * 1000.0, zs=z)
        hf = sum(zi * h for zi, h in zip(z, self.hf))
        return tot * (phase.H() + hf) / 3600.0

    def t_from_h(self, n, h_kw, p_kpa, lo=250.0, hi=700.0):
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if self.h(n, mid, p_kpa) > h_kw:
                hi = mid
            else:
                lo = mid
        return 0.5 * (lo + hi)

    def bubble_pr(self, n, p_kpa):
        z, _ = self._z(n)
        return self.flasher.flash(P=p_kpa * 1000.0, VF=0, zs=z).T

    def dew_pr(self, n, p_kpa):
        z, _ = self._z(n)
        return self.flasher.flash(P=p_kpa * 1000.0, VF=1, zs=z).T

    def psat(self, c, t):
        if c == "HEP":
            tb = 519.2  # K, NIST Chemistry WebBook (CAS 103-76-4)
            return 101325.0 * math.exp(-HEP_HVAP / R * (1.0 / t - 1.0 / tb))
        return self.vp[c](t)

    def bubble_raoult(self, n, p_kpa):
        tot = sum(n.values())
        lo, hi = 250.0, 800.0
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            p = sum(v / tot * self.psat(c, mid) for c, v in n.items())
            if p > p_kpa * 1000.0:
                hi = mid
            else:
                lo = mid
        return 0.5 * (lo + hi)

    def compress(self, n, t_in, p_in, p_out, eta):
        """Discharge temperature and power (kW) on the Peng-Robinson entropy."""
        z, tot = self._z(n)
        r_in = self.flasher.flash(T=t_in, P=p_in * 1000.0, zs=z)
        s_in, h_in = r_in.S(), r_in.H()
        h_s = self.flasher.flash(S=s_in, P=p_out * 1000.0, zs=z).H()
        h_out = h_in + (h_s - h_in) / eta
        t_out = self.flasher.flash(H=h_out, P=p_out * 1000.0, zs=z).T
        return t_out, tot * (h_out - h_in) / 3600.0


def mass(n, comps):
    return sum(v * comps[c]["molar_mass"] for c, v in n.items())


def selectivities():
    mw = {"EDA": 60.100, "PIP": 86.138, "DETA": 103.169, "AEEA": 104.153, "AEP": 129.208,
          "HEP": 130.191, "TETA": 146.238}
    n = {c: SPLIT_WT[c] / mw[c] for c in SPLIT_WT}
    mea = sum(n[c] * MEA_PER[c] for c in n)
    return {c: n[c] / mea for c in n}, mea


def main() -> None:
    fs, comps, streams = load()
    pr = Props(comps)
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    t = {sid: state(s, "temperature") for sid, s in streams.items()}
    p = {sid: state(s, "pressure") for sid, s in streams.items()}
    mflow = {sid: state(s, "flow") for sid, s in streams.items()}
    out: dict[str, dict] = {}

    # ---- the split (D-004)
    sel, mea100 = selectivities()
    print(f"R101 selectivities from US 5 750 790 A, Example 41: MEA {mea100:.5f} kmol per 100 kg "
          "of amines; per kmol MEA converted " + ", ".join(f"{c} {v:.12f}" for c, v in sel.items()))

    # ---- the high-pressure flashes (D-006): checks of V-101's and V-102's splits
    # each flash at its vessel's pressure, that of its gas outlet (V-101 12 400, V-102 2000 kPa(a))
    for sid, tt, pp, gas_id, label in (("S13", t["S13"], p["S9"], "S9", "V-101"),
                                       ("S17", t["S17"], p["S18"], "S18", "V-102")):
        res = pr.flash(n[sid], tt, pp)
        tot = sum(n[sid].values())
        vap = {c: res.VF * tot * y for c, y in zip(ORDER, res.gas.zs)} if res.gas else {}
        rec = {c: vap[c] / n[sid][c] for c in ("H2", "NH3") if n[sid].get(c)}
        model = {c: n[gas_id].get(c, 0.0) / n[sid][c] for c in rec}
        print(f"{label} Peng-Robinson flash at {tt} K, {pp} kPa(a): to the gas "
              + ", ".join(f"{c} {v:.4f} (flowsheet {model[c]:.4f})" for c, v in rec.items()))

    # ---- compressors (D-005, D-006): K-101 and K-104 cooled to 313.15 K after compression
    _, w_k101 = pr.compress(n["S3"], t["S3"], p["S3"], p["S4"], ETA_COMPRESSOR)
    out["P2"] = {"duty": round(w_k101 / ETA_DRIVE, 1)}
    q_comp_cool = pr.h(n["S3"], t["S3"], p["S3"]) + w_k101 - pr.h(n["S4"], t["S4"], p["S4"])
    # K-104: two stages (pressure ratio about 6.5); the intercooler at 313.15 K condenses most of
    # the ammonia, which is pumped to the discharge (its work neglected), the gas compressed on
    p_mid = math.sqrt(p["S18"] * p["S20"])
    _, w1 = pr.compress(n["S18"], t["S18"], p["S18"], p_mid, ETA_COMPRESSOR)
    res = pr.flash(n["S18"], t["S20"], p_mid)
    tot18 = sum(n["S18"].values())
    gas = {c: res.VF * tot18 * y for c, y in zip(ORDER, res.gas.zs) if y > 0} if res.gas else {}
    w2 = pr.compress(gas, t["S20"], p_mid, p["S20"], ETA_COMPRESSOR)[1] if gas else 0.0
    out["P5"] = {"duty": round((w1 + w2) / ETA_DRIVE, 1)}
    q_comp_cool += pr.h(n["S18"], t["S18"], p["S18"]) + w1 + w2 - pr.h(n["S20"], t["S20"], p["S20"])
    # M102 adiabatic (S4 and S14 at 313.15 K)
    h5 = sum(pr.h(n[s], t[s], p[s]) for s in ("S4", "S14"))
    t["S5"] = round(pr.t_from_h(n["S5"], h5, p["S5"]), 2)
    out["S5"] = {"temperature": t["S5"]}
    t["S6"], w_k102 = pr.compress(n["S5"], t["S5"], p["S5"], p["S6"], ETA_COMPRESSOR)
    t["S6"] = round(t["S6"], 2)
    out["S6"] = {"temperature": t["S6"]}
    out["P3"] = {"duty": round(w_k102 / ETA_DRIVE, 1)}

    # ---- P-101 (ammonia) and P-102 (MEA), M101 adiabatic (D-005)
    nh3_kg = mflow["S2"] + mflow["S19"]
    mea_kg = mflow["S1"] + mflow["S31"]
    w_p101 = nh3_kg / RHO["NH3"] / 3600.0 * (p["S7"] - p["S19"]) / ETA_PUMP
    w_p102 = mea_kg / RHO["MEA"] / 3600.0 * (p["S7"] - p["S1"]) / ETA_PUMP
    out["P1"] = {"duty": round((w_p101 + w_p102) / ETA_DRIVE, 1)}
    h7 = (sum(pr.h(n[s], t[s], p[s]) for s in ("S1", "S2", "S19", "S31", "S6", "S20"))
          + w_p101 + w_p102)
    t["S7"] = round(pr.t_from_h(n["S7"], h7, p["S7"]), 2)
    out["S7"] = {"temperature": t["S7"]}

    # ---- R101 adiabatic (D-005): the outlet temperature from the inlet enthalpy
    h10 = pr.h(n["S10"], t["S10"], p["S10"])
    t["S11"] = round(pr.t_from_h(n["S11"], h10, p["S11"]), 2)
    out["S11"] = {"temperature": t["S11"]}
    q_rx = sum(-(n["S11"].get(c, 0.0) - n["S10"].get(c, 0.0)) * pr.hf[i]
               for i, c in enumerate(ORDER)) / 3600.0  # kmol/h x J/mol = kJ/h
    print(f"R101: heat of reaction released {q_rx:.1f} kW at 298 K; adiabatic rise "
          f"{t['S11'] - t['S10']:.2f} K ({t['S10']} -> {t['S11']} K)")

    # ---- E-101 feed-effluent, E-102 trim heater, E-103 trim cooler (D-005, D-006)
    t["S12"] = round(t["S7"] + APPROACH_E101, 2)
    out["S12"] = {"temperature": t["S12"]}
    q1 = pr.h(n["S11"], t["S11"], p["S11"]) - pr.h(n["S12"], t["S12"], p["S12"])
    out["Q1"] = {"duty": round(q1, 1)}
    h8 = pr.h(n["S7"], t["S7"], p["S7"]) + q1
    t["S8"] = round(pr.t_from_h(n["S8"], h8, p["S8"]), 2)
    out["S8"] = {"temperature": t["S8"]}
    if t["S8"] > t["S11"] - 5.0:
        raise SystemExit(f"E-101: the feed leaves at {t['S8']} K, too close to the effluent's {t['S11']} K")
    out["Q2"] = {"duty": round(pr.h(n["S10"], t["S10"], p["S10"]) - h8, 1)}
    q3 = pr.h(n["S12"], t["S12"], p["S12"]) - pr.h(n["S13"], t["S13"], p["S13"])
    out["Q3"] = {"duty": round(q3 + q_comp_cool, 1)}

    # ---- C-101 (D-006): total condensation to the 313 K reflux drum; bottoms at the bubble point
    t["S21"] = round(pr.bubble_pr(n["S21"], p["S21"]), 2)
    out["S21"] = {"temperature": t["S21"]}
    t_dew_101 = pr.dew_pr(n["S17"], p["S17"])
    q5 = (1 + REFLUX["C101"]) * (pr.h_phase(n["S17"], t_dew_101, p["S17"], True)
                                 - pr.h(n["S17"], t["S17"], p["S17"]))
    out["Q5"] = {"duty": round(q5, 1)}
    # ---- C-102 (D-006): vapour overhead at its dew point, bottoms at their bubble point
    t["S22"] = round(pr.dew_pr(n["S22"], p["S22"]), 2)
    t["S24"] = round(pr.bubble_pr(n["S24"], p["S24"]), 2)
    out["S22"] = {"temperature": t["S22"]}
    out["S24"] = {"temperature": t["S24"]}
    t["S23"], w_k103 = pr.compress(n["S22"], t["S22"], p["S22"], p["S23"], ETA_COMPRESSOR)
    t["S23"] = round(t["S23"], 2)
    out["S23"] = {"temperature": t["S23"]}
    out["P4"] = {"duty": round(w_k103 / ETA_DRIVE, 1)}
    q4 = (q5 + pr.h(n["S17"], t["S17"], p["S17"]) + pr.h(n["S21"], t["S21"], p["S21"])
          - pr.h(n["S16"], t["S16"], p["S16"]) - pr.h(n["S23"], t["S23"], p["S23"]))
    out["Q4"] = {"duty": round(q4, 1)}
    # C-102 has no reboiler: its balance must close on the feed's own heat (D-006)
    q6 = (pr.h(n["S22"], t["S22"], p["S22"]) + pr.h(n["S24"], t["S24"], p["S24"])
          - pr.h(n["S21"], t["S21"], p["S21"]))
    print(f"C-102: heat needed beyond the feed's own {q6:.0f} kW (adiabatic if small)")
    if abs(q6) > 100.0:
        raise SystemExit("C-102 does not close adiabatically: adjust its water split")

    # ---- C-103 and the amine columns (D-007, D-008): top at the distillate's bubble point at the
    # top pressure, bottoms at their bubble point (Raoult), the condenser condenses the boil-up at
    # reflux R and cools the product to its rundown temperature, the reboiler closes the balance
    cols = (("C103", "S24", "S25", "S26", "Q7", "Q8"),
            ("C201", "S26", "S27", "S28", "Q9", "Q10"),
            ("C202", "S28", "S29", "S30", "Q11", "Q12"),
            ("C203", "S30", "S31", "S32", "Q13", "Q14"),
            ("C204", "S32", "S33", "S34", "Q15", "Q16"),
            ("C205", "S34", "S35", "S36", "Q17", "Q18"))
    tops = {}
    for col, feed, top, bot, qreb, qcond in cols:
        t_top = pr.bubble_raoult(n[top], TOP_P[col])
        tops[col] = t_top
        p_bot = BOTTOM_P_C205 if bot == "S36" else p[bot]
        t["%s_bot" % col] = t_bot = round(pr.bubble_raoult(n[bot], p_bot), 2)
        if bot != "S36":
            t[bot] = t_bot
            out[bot] = {"temperature": t_bot}
        if top == "S31":  # the recycle MEA leaves at its condensing temperature
            t[top] = round(t_top, 2)
            out[top] = {"temperature": t[top]}
        latent = (pr.h_phase(n[top], t_top + 0.01, TOP_P[col], True)
                  - pr.h_phase(n[top], t_top, TOP_P[col], False))
        qc = (1 + REFLUX[col]) * latent + pr.h_phase(n[top], t_top, TOP_P[col], False) \
            - pr.h(n[top], t[top], p[top])
        h_bot_hot = pr.h(n[bot], t_bot, p_bot)
        q_bot_cool = 0.0
        if bot == "S36":  # the heavy amines cooled from the bottoms to storage in C-205's coolers
            q_bot_cool = h_bot_hot - pr.h(n[bot], t[bot], p[bot])
        qr = qc + q_bot_cool + pr.h(n[top], t[top], p[top]) + pr.h(n[bot], t[bot], p[bot]) \
            - pr.h(n[feed], t[feed], p[feed])
        out[qreb] = {"duty": round(qr, 1)}
        out[qcond] = {"duty": round(qc + q_bot_cool, 1)}
        print(f"{col}: top {TOP_P[col]} kPa(a) at {t_top:.1f} K, bottoms {p_bot} kPa(a) at "
              f"{t_bot:.1f} K; reboiler {qr:.0f} kW, condenser and coolers {qc + q_bot_cool:.0f} kW")
    out["P6"] = {"duty": round(sum(VACUUM_KW.values()) + OTHER_PUMPS_KW, 1)}

    # ---- the steam levels (D-009): each reboiler 10 K below its steam's saturation
    hps = {"Q4": t["S21"], "Q7": t["S26"]}
    mps = {"Q2": t["S10"], "Q9": t["S28"], "Q11": t["S30"], "Q13": t["S32"],
           "Q15": t["S34"], "Q17": t["C205_bot"]}
    for q, tt in hps.items():
        if tt > 523.5 - 10.0:
            print(f"warning: {q} at {tt} K needs more than HP steam at 4000 kPa(a)")
    for q, tt in mps.items():
        if tt > 471.4 - 10.0:
            print(f"warning: {q} at {tt} K needs more than MP steam at 1500 kPa(a)")

    # ---- summary per kg of amines
    prods = {"EDAP": "S27", "PIPP": "S29", "DETAP": "S33", "AEEAP": "S35", "HVYP": "S36"}
    total = sum(mflow[s] for s in prods.values())
    print("\nproducts (kg/h, wt% of the main component):")
    main = {"S27": "EDA", "S29": "PIP", "S33": "DETA", "S35": "AEEA", "S36": "TETA"}
    for k, s in prods.items():
        m = {c: v * comps[c]["molar_mass"] for c, v in n[s].items()}
        tot = sum(m.values())
        print(f"  {k} {mflow[s]:.1f} ({100 * mflow[s] / total:.1f} %): "
              + ", ".join(f"{c} {100 * v / tot:.2f}" for c, v in sorted(m.items(), key=lambda x: -x[1])[:4]))
    duty = {k: v["duty"] for k, v in out.items() if "duty" in v}
    hp = sum(duty[q] for q in ("Q4", "Q7"))
    mp = sum(duty[q] for q in ("Q2", "Q9", "Q11", "Q13", "Q15", "Q17"))
    cw = sum(duty[q] for q in ("Q3", "Q5", "Q8", "Q10", "Q12", "Q14", "Q16", "Q18"))
    pw = sum(duty[q] for q in ("P1", "P2", "P3", "P4", "P5", "P6"))
    print(f"\namines {total:.1f} kg/h: HP steam {hp:.0f} kW ({hp / total:.3f} kWh/kg), MP steam "
          f"{mp:.0f} kW ({mp / total:.3f}), cooling water {cw:.0f} kW ({cw / total:.3f}), power "
          f"{pw:.0f} kW ({pw / total:.4f}); MEA {mflow['S1'] / total:.4f}, NH3 "
          f"{mflow['S2'] / total:.4f}, H2 {mflow['S3'] / total:.5f} kg/kg")
    # overall energy check: everything in = everything out (kW, on the formation basis)
    feeds_h = sum(pr.h(n[s], t[s], p[s]) for s in ("S1", "S2", "S3"))
    prods_h = sum(pr.h(n[s], t[s], p[s]) for s in ("S15", "S25", "S27", "S29", "S33", "S35", "S36"))
    resid = feeds_h + hp + mp + pw * ETA_DRIVE - cw - prods_h
    # heat not booked on an energy stream: the separators V-101, V-102 and X-101 and the let-down
    # of S16 are taken as isothermal (their component splits are not equilibrium flashes)
    sep = (pr.h(n["S13"], t["S13"], p["S13"]) - pr.h(n["S9"], t["S9"], p["S9"])
           - pr.h(n["S16"], t["S16"], p["S16"])
           + pr.h(n["S17"], t["S17"], p["S17"]) - pr.h(n["S18"], t["S18"], p["S18"])
           - pr.h(n["S19"], t["S19"], p["S19"]))
    other = OTHER_PUMPS_KW + sum(VACUUM_KW.values())
    print(f"overall energy balance: residual {resid:.0f} kW of {hp + mp:.0f} kW of steam; of it "
          f"{sep:.0f} kW the isothermal separators and let-down (not booked) and {other * ETA_DRIVE:.0f} kW "
          "the vacuum and column pumps' work (not in the stream enthalpies)")
    if any(v < 0 for v in duty.values()):
        raise SystemExit("a duty came out negative: " + ", ".join(f"{k} {v}" for k, v in duty.items() if v < 0))

    print("\n| item | value | unit |\n|---|---|---|")
    for k, v in out.items():
        q = "temperature" if "temperature" in v else "duty"
        print(f"| {k} | {v[q]} | {'K' if q == 'temperature' else 'kW'} |")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
