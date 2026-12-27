"""What core cannot calculate in the nitrobenzene plant (DESIGN.md D-009).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications for the product rate, the benzene excess, the mixed acid's nitric
acid and the alkaline wash water's caustic), the conversion reactor R101, the component
separators and the two recycles (tears S20, S30). This script reads the streams propagate wrote
and gives what core has no model for (DESIGN.md L-1 to L-4):

- the temperatures of the streams core does not derive: the mixed acid S4 and the benzene S5
  (adiabatic mixers), the nitrator's outlet S6 (adiabatic, with the effective heat of nitration
  in mixed acid) and with it the separator's crude S8 and spent acid S9, the heated spent acid
  S10, the outlets of the three washes (S15, S16, S21, S22, S24, S25), the dilute caustic S19, the
  effluent S33, the column feed S26 after the feed/bottoms exchanger and the cooled bottoms S31;
- every duty and power (kW), the energy streams Q1 to Q7 and P1 to P4.

Enthalpy basis: liquids from 298.15 K at constant mass heat capacities (the CRC standard-state
liquid values packaged in chemicals 1.5.2; the nitro by-products at nitrobenzene's, ASSUMED);
mixtures, the sulfuric acid included, at the mass-weighted sum (ideal mixing, ASSUMED, L-2);
vapours from the liquid at their temperature through the heat of vaporization at that
temperature (thermo 0.6.1). The nitration releases -117 kJ/mol of nitrobenzene in mixed acid
(SRC-5); the water flashed off the acid takes its heat of vaporization and its partial heat of
desorption from the acid, HDES (Zeleznik 1991, SRC-15); the nitric acid's water releases the same HDES when it
dilutes the circulating acid at the tee. Heats of dilution of the make-up acid, of the caustic
and of the acids in the wash water, and the neutralisation of the nitrophenols are left out
(each below about 25 kW, DESIGN.md D-009).

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15

# liquid heat capacities, kJ/(kg K): the CRC standard-state values in J/(mol K) as chemicals 1.5.2
# packages them (CRC_standard_data: benzene 136.0, nitrobenzene 185.8, nitric acid 109.9,
# sulfuric acid 138.9, water 75.3) over the molar masses of process/materials.yaml (DESIGN.md
# SRC-8); dinitrobenzene and the nitrophenols (no packaged value) at nitrobenzene's, the dissolved
# caustic at water's, nitric oxide as an ideal gas (29.9 J/(mol K)), each ASSUMED
CP = {
    "BZ": 136.0 / 78.114,
    "NB": 185.8 / 123.111,
    "HNO3": 109.9 / 63.012,
    "H2SO4": 138.9 / 98.072,
    "H2O": 75.3 / 18.015,
    "DNB": 185.8 / 123.111,
    "DNP": 185.8 / 123.111,
    "PA": 185.8 / 123.111,
    "NAOH": 75.3 / 18.015,
    "NOX": 29.9 / 30.006,
}
MW = {"BZ": 78.114, "NB": 123.111, "DNB": 168.108, "DNP": 184.107, "PA": 229.104,
      "HNO3": 63.012, "H2SO4": 98.072, "H2O": 18.015, "NOX": 30.006, "NAOH": 39.997}
# heats of vaporization, kJ/kmol, at the temperatures used, as thermo 0.6.1 gives them with its
# default methods (water and benzene HEOS fits, nitrobenzene VDI PPDS, nitric acid
# Morgan-Kobayashi), fixed here so that the script runs without thermo; `--check-thermo` prints
# thermo's values beside them
HVAP = {
    ("H2O", 373.15): 40649.7,
    ("HNO3", 373.15): 38768.5,
    ("BZ", 315.4): 32898.8,
    ("H2O", 315.4): 43247.3,
    ("NB", 315.4): 53931.5,
}

# design choices (DESIGN.md D-005 to D-009), ASSUMED unless the source says otherwise
DH_NITRATION = -117000.0  # kJ/kmol of nitrobenzene formed, in mixed acid (SRC-5)
# kJ/kmol: partial heat of desorption of water from the acid, the negative of water's relative
# partial molar enthalpy in Zeleznik's Table 7 at 350 K (its highest temperature) relative to
# pure water at 350 K: 10.2 kJ/mol at the spent acid's 68.6 wt% (x1 0.286) and 11.6 at the
# circulating acid's 70.8 wt% (x1 0.308); the mean over the flash's concentration path (SRC-15)
HDES = 10900.0
T_FLASH = 373.15  # K, the reconcentrated acid and the flash vapour (D-005)
T_COND = 313.15  # K, the flash condensate (D-005)
T_CRUDE_COOLED = 323.15  # K, the crude to the acid wash (D-006)
T_TOP = 315.4  # K, the column's top vapour: benzene and water boiling as two liquids at 35 kPa(a) (thermo)
T_DECANT = 313.15  # K, C-101's condensate and decanter (D-008)
T_BOTTOMS = 447.7  # K, nitrobenzene boiling at 40 kPa(a) (D-008)
T_PRODUCT = 313.15  # K, to storage (D-008)
APPROACH_E104 = 30.0  # K, the bottoms leave E-104 this much above the column feed (D-009)
REFLUX = 1.0  # C-101's reflux ratio on the decanted top product (D-008)
RHO_ACID = 1615.0  # kg/m3 of about 70 wt% sulfuric acid (ASSUMED, D-009)
DP_ACID = 600.0 - 10.0  # kPa, P-101 from the flash to the tee
ETA_PUMP = 0.70
P2_KW = 75.0  # the flash concentrator's vacuum pump (non-condensables and leaks), ASSUMED
P3_KW = 100.0  # the wash, effluent and acid-side pumps (two thirds of a 150 kW lump), ASSUMED
P4_KW = 50.0  # C-101's vacuum system, reflux and product pumps (one third of the lump), ASSUMED


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    return flowsheet, comps, streams


def mass(stream, comps):
    """Component mass flows, kg/h, of a stream as propagate wrote it."""
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow * x[c] * comps[c]["molar_mass"] / mw for c in x if x[c] > 0}
    return {c: flow * x[c] for c in x if x[c] > 0}


def h_liq(m, t):
    """Enthalpy of a liquid, kW, from 298.15 K."""
    return sum(f * CP[c] for c, f in m.items()) * (t - T0) / 3600.0


def h_vap(m, t):
    """Enthalpy of a vapour, kW: the liquid heated to t and vaporised at t."""
    q = h_liq(m, t)
    for c, f in m.items():
        if c == "NOX":
            continue
        q += f / MW[c] * HVAP[(c, t)] / 3600.0
    return q


def t_of(m, h_kw):
    """The temperature of a liquid of enthalpy h_kw."""
    return T0 + h_kw * 3600.0 / sum(f * CP[c] for c, f in m.items())


def main() -> None:
    fs, comps, streams = load()

    def m(sid):
        return mass(streams[sid], comps)

    def t_given(sid):
        return streams[sid]["state"]["design"]["temperature"]["value"]

    out = {}
    temps = {}

    def setT(sid, t):
        temps[sid] = t

    def T(sid):
        return temps.get(sid, t_given(sid))

    def mix(out_sid, in_sids, extra_kw=0.0):
        h = sum(h_liq(m(s), T(s)) for s in in_sids) + extra_kw
        setT(out_sid, t_of(m(out_sid), h))

    # M101: the circulating acid S20, the nitric acid S2 and the make-up S3; the nitric acid's
    # water dilutes the acid and releases HDES per kmol
    q_dil = m("S2")["H2O"] / MW["H2O"] * HDES / 3600.0
    mix("S4", ("S20", "S2", "S3"), q_dil)
    # M102: fresh and recycle benzene
    mix("S5", ("S1", "S30"))
    # R101 adiabatic: the nitration's heat on the nitrobenzene formed (side reactions' heats left out)
    nb_formed = (m("S6")["NB"] - m("S5").get("NB", 0.0)) / MW["NB"]
    q_rx = -DH_NITRATION * nb_formed / 3600.0
    mix("S6", ("S4", "S5"), q_rx)
    t6 = temps["S6"]
    for sid in ("S8", "S9"):
        setT(sid, t6)

    # E101 + V102: the flash takes the water's heat of vaporization at T_FLASH and its heat of
    # desorption from the acid; E101 brings what the spent acid's sensible heat does not
    vap = m("S11")
    q_need = h_vap(vap, T_FLASH) + h_liq(m("S12"), T_FLASH) + vap["H2O"] / MW["H2O"] * HDES / 3600.0
    q1 = q_need - h_liq(m("S9"), t6)
    if q1 < 0:
        raise SystemExit(f"the nitrator's heat exceeds the flash's need by {-q1:.0f} kW (D-009)")
    setT("S10", t_of(m("S10"), h_liq(m("S9"), t6) + q1))
    out["Q1"] = {"duty": round(q1, 1)}
    # E102: the flash vapour condensed and cooled to T_COND
    q2 = h_vap(vap, T_FLASH) - h_liq(m("S13"), T_COND)
    out["Q2"] = {"duty": round(q2, 1)}
    out["P2"] = {"duty": P2_KW}
    # P101
    vol = sum(m("S12").values()) / RHO_ACID / 3600.0  # m3/s
    p1 = vol * DP_ACID / ETA_PUMP
    out["P1"] = {"duty": round(p1, 1)}

    # E103: the crude cooled to the acid wash
    q3 = h_liq(m("S8"), t6) - h_liq(m("S14"), T_CRUDE_COOLED)
    out["Q3"] = {"duty": round(q3, 1)}

    # the washes, adiabatic: both outlets at the mixed temperature
    def wash(ins, outs):
        h = sum(h_liq(m(s), T(s)) for s in ins)
        tot = {}
        for s in outs:
            for c, f in m(s).items():
                tot[c] = tot.get(c, 0.0) + f
        t = t_of(tot, h)
        for s in outs:
            setT(s, t)

    wash(("S14", "S13"), ("S15", "S16"))
    mix("S19", ("S17", "S18"))
    wash(("S15", "S19"), ("S21", "S22"))
    wash(("S21", "S23"), ("S24", "S25"))
    mix("S33", ("S16", "S25", "S29"))

    # E104: the bottoms S28 leave APPROACH_E104 above the column feed S24 and heat it (Q4)
    t31 = T("S24") + APPROACH_E104
    setT("S31", t31)
    q4 = h_liq(m("S28"), T_BOTTOMS) - h_liq(m("S31"), t31)
    out["Q4"] = {"duty": round(q4, 1)}
    setT("S26", t_of(m("S26"), h_liq(m("S24"), T("S24")) + q4))

    # C101: the top vapour (1 + REFLUX) times the decanted top product S27, condensed at
    # T_DECANT (Q5); the reboiler (Q6) closes the column's balance
    top = {c: f * (1.0 + REFLUX) for c, f in m("S27").items()}
    q5 = h_vap(top, T_TOP) - h_liq(top, T_DECANT)
    q6 = q5 + h_liq(m("S27"), T_DECANT) + h_liq(m("S28"), T_BOTTOMS) - h_liq(m("S26"), T("S26"))
    out["Q5"] = {"duty": round(q5, 1)}
    out["Q6"] = {"duty": round(q6, 1)}
    out["P3"] = {"duty": P3_KW}
    out["P4"] = {"duty": P4_KW}

    # E105: the product to storage
    q7 = h_liq(m("S31"), t31) - h_liq(m("S32"), T_PRODUCT)
    out["Q7"] = {"duty": round(q7, 1)}

    for sid, t in temps.items():
        out.setdefault(sid, {})["temperature"] = round(t, 2)

    product = sum(m("S32").values())
    print("temperatures: " + ", ".join(f"{s} {t:.2f} K" for s, t in temps.items()))
    print(f"nitration heat {q_rx:.1f} kW on {nb_formed:.3f} kmol/h; tee dilution {q_dil:.1f} kW")
    print(f"flash: {vap['H2O']:.1f} kg/h water at {T_FLASH} K needs {q_need - h_liq(m('S9'), T_FLASH):.1f} kW above S9 at {T_FLASH} K")
    for k in ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "P1", "P2", "P3", "P4"):
        print(k, out[k], f"{out[k]['duty'] / product:.4f} kWh/kg")
    steam = q1 + q6
    cw = q2 + q3 + q5 + q7
    power = p1 + P2_KW + P3_KW + P4_KW
    print(f"per kg of product ({product:.1f} kg/h): steam {steam / product:.4f} kWh, cooling water {cw / product:.4f} kWh, power {power / product:.4f} kWh")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


def check_thermo() -> None:
    """Print the heats of vaporization HVAP holds, from thermo (core's environment)."""
    from thermo import Chemical  # noqa: PLC0415

    names = {"H2O": "water", "HNO3": "nitric acid", "BZ": "benzene", "NB": "nitrobenzene"}
    for (c, t), v in HVAP.items():
        print(c, t, v, round(Chemical(names[c]).EnthalpyVaporization(t), 1))


if __name__ == "__main__":
    import sys

    if "--check-thermo" in sys.argv:
        check_thermo()
    else:
        main()
