"""What core cannot calculate in the clinker plant (DESIGN.md D-005 to D-009, L-1).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml: the raw
materials for the clinker rate and the raw meal of CEMCAP D3.2 (design specifications), the
conversion steps of process/reactions.yaml (calcination, combustion, sulfur capture, NOx, SNCR and
the clinker phases in the order of the Bogue calculation), the separators' splits, the air
specifications and the three recycles (tears S10, S24, S29). This script reads the streams
propagate wrote and gives what core has no model for:

- the coal S14: the fuel that closes the energy balance of the kiln system (preheater, calciner,
  SNCR, rotary kiln and grate cooler), D-008. Run propagate and this script in turn until the coal
  no longer changes (it prints the change);
- the cooler's heat Q1 (the clinker's sensible heat from the kiln to the cooler outlet) and the
  power P1 to P5 (D-009);
- checks: the clinker's oxides, moduli and Bogue phases against the model's phases (D-005), the
  NOx, CO and NH3 at the stack (D-007), the cooler's and the raw mill's heat balances (D-008).

Energy basis (D-008): enthalpies with formation at 298.15 K from the NASA Glenn polynomials
(McBride, Gordon and Reno 1993) that Cantera ships (nasa_condensed.yaml for the solids and liquid
water, gri30.yaml for the gases, whose thermo are the same NASA fits); every solid component is its
mineral or oxide there, MIN is rutile (it stands for the minor constituents, L-2). The coal is its
elements with its moisture; its enthalpy is corrected so that it releases the source's lower
heating value. The clinker phases have no data in these files (L-1): a phase is its oxides plus the
heat of clinker formation of the zur Strassen equation's silica and iron terms (Kolip 2019,
SRC-3, eq. 30), -2142 kJ per kg SiO2 and -247 kJ per kg Fe2O3 bound in the clinker; the same
equation's alumina term, +1721 kJ per kg Al2O3 of the raw meal, is counted as the clay's
dehydration, whose water the mass balance does not carry (L-2). The wall losses are Kolip's (SRC-3,
Table 4, five stages): 140 (cyclones) + 50 (calciner) + 200 (kiln) + 30 (cooler) kJ/kg clinker.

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

# design inputs (DESIGN.md), with their sources
LHV_COAL = 27150.0  # kJ/kg as fired, CEMCAP D3.2 Table 3.3
WALL_LOSS = 140.0 + 50.0 + 200.0 + 30.0  # kJ/kg clinker, Kolip 2019 Table 4 (five stages)
COOLER_WALL = 30.0  # kJ/kg clinker, of WALL_LOSS
ZS_SIO2 = -2142.0  # kJ/kg SiO2 in the clinker, zur Strassen (Kolip 2019 eq. 30)
ZS_FE2O3 = -247.0  # kJ/kg Fe2O3 in the clinker
ZS_AL2O3 = 1721.0  # kJ/kg Al2O3 of the raw meal (the clay's dehydration)
ZS_CAO = 3200.0  # kJ/kg CaO from CaCO3 (zur Strassen, for the comparison only)
ZS_MGO = 2715.0  # kJ/kg MgO from MgCO3 (zur Strassen, for the comparison only)
ELEC_KWH_T = 70.0  # kWh/t clinker, CSI/ECRA 2017 Annex II (GNR-2014 reference plant)
# shares of that electricity (D-009): CSI/ECRA 2017 Paper No. 2 gives the plant's split as raw
# material preparation 25 %, fuel preparation 3 %, clinker production 25 %; their ratio is kept;
# the split of clinker production into main fan, kiln and cooler is ASSUMED
ELEC_SHARES = {"P1": 25.0 / 53.0, "P5": 3.0 / 53.0,
               "P2": 25.0 / 53.0 * 0.30, "P3": 25.0 / 53.0 * 0.45, "P4": 25.0 / 53.0 * 0.25}

# component -> (source, species name) of its NASA polynomial
_COND = {s.name: s for s in ct.Species.list_from_file("nasa_condensed.yaml")}
_GAS = {s.name: s for s in ct.Species.list_from_file("gri30.yaml")}
_SO2 = next(s for s in ct.Species.list_from_file("nasa_gas.yaml") if s.name == "SO2")
FRESH = ("S1", "S2", "S3", "S4")  # the raw materials
SOLID = {"CACO3": "CaCO3(caL)", "MGCO3": "MgCO3(s)", "AL2O3": "AL2O3(a)",
         "FE2O3": "Fe2O3(s)", "MIN": "TiO2(ru)", "CAO": "CaO(s)", "MGO": "MgO(s)",
         "CASO4": "CaSO4(s)", "C": "C(gr)", "S": "S(cr1)"}
GAS = {"N2": "N2", "O2": "O2", "CO2": "CO2", "CO2F": "CO2", "CO": "CO", "NOX": "NO2", "NH3": "NH3",
       "H2O": "H2O", "H2": "H2"}
# the clinker phases as their oxides (kmol per kmol)
PHASES = {"C3S": {"CAO": 3, "SIO2": 1}, "C2S": {"CAO": 2, "SIO2": 1},
          "C3A": {"CAO": 3, "AL2O3": 1}, "C4AF": {"CAO": 4, "AL2O3": 1, "FE2O3": 1}}
M = {"CAO": 56.077, "SIO2": 60.083, "AL2O3": 101.961, "FE2O3": 159.687, "MGO": 40.304}


def h_species(cid: str, t: float, liquid_water: bool) -> float:
    """kJ/kmol, with the formation enthalpy at 298.15 K."""
    if cid == "SIO2":
        sp = _COND["SiO2(Lqz)" if t < 847.0 else "SiO2(hqz)"]
    elif cid == "H2O" and liquid_water:
        sp = _COND["H2O(L)"]
    elif cid in SOLID:
        sp = _COND[SOLID[cid]]
    else:
        sp = _GAS[GAS[cid]]
    return sp.thermo.h(t) / 1000.0


def load():
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in mat["components"]}
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    return fs, comps, streams


def kmol(stream, comps) -> dict[str, float]:
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow / mw * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 0}


def kg(stream) -> float:
    return stream["state"]["design"]["flow"]["value"]


def temp(stream) -> float:
    return stream["state"]["design"]["temperature"]["value"]


def oxides(flows: dict[str, float]) -> dict[str, float]:
    """kmol/h of the oxides the clinker phases stand for."""
    ox: dict[str, float] = {}
    for c, n in flows.items():
        for o, k in PHASES.get(c, {c: 1}).items():
            ox[o] = ox.get(o, 0.0) + k * n
    return ox


def clinker_formation(flows: dict[str, float]) -> float:
    """kW: the heat of forming the phases from their oxides (zur Strassen's SiO2 and Fe2O3 terms)."""
    si = sum(PHASES[p].get("SIO2", 0) * flows.get(p, 0.0) for p in PHASES) * M["SIO2"]
    fe = sum(PHASES[p].get("FE2O3", 0) * flows.get(p, 0.0) for p in PHASES) * M["FE2O3"]
    return (ZS_SIO2 * si + ZS_FE2O3 * fe) / 3600.0


def enthalpy(flows: dict[str, float], t: float, liquid_water: bool = False) -> float:
    """kW of a stream, with formation; the clinker phases as oxides plus their formation."""
    total = 0.0
    for c, n in oxides(flows).items():
        total += n * h_species(c, t, liquid_water)
    return total / 3600.0 + clinker_formation(flows)


def coal_correction(flows: dict[str, float], mass: float) -> float:
    """kW to add to the coal's elemental enthalpy so that it releases the source's LHV."""
    burnt = {"CO2": flows.get("C", 0.0), "H2O": flows.get("H2", 0.0) + flows.get("H2O", 0.0),
             "N2": flows.get("N2", 0.0)}
    o2 = flows.get("C", 0.0) + 0.5 * flows.get("H2", 0.0) - flows.get("O2", 0.0)
    so2 = flows.get("S", 0.0)
    # the burning part only: the ash's oxides pass unchanged and carry no heat of combustion
    h_in = sum(n * h_species(c, T0, c == "H2O") for c, n in flows.items()
               if c in ("C", "H2", "O2", "N2", "S", "H2O"))
    h_out = sum(n * h_species(c, T0, False) for c, n in burnt.items())
    h_out += so2 * _SO2.thermo.h(T0) / 1000.0 - o2 * h_species("O2", T0, False)
    lhv_elements = (h_in - h_out) / 3600.0  # kW released by the elements
    return -(lhv_elements - LHV_COAL * mass / 3600.0)


def per_t(kw: float, clk: float) -> float:
    """kW -> MJ per t of clinker."""
    return kw * 3.6 / (clk / 1000.0)


def main() -> None:
    fs, comps, streams = load()
    f = {sid: kmol(s, comps) for sid, s in streams.items() if "flow" in s["state"]["design"]}
    clk = kg(streams["S31"])
    coal = kg(streams["S14"])

    # ---------------------------------------------------------------- clinker
    ox = oxides(f["S31"])
    ox_kg = {o: n * (M[o] if o in M else comps[o]["molar_mass"]) for o, n in ox.items()}
    wt = {o: 100.0 * v / clk for o, v in ox_kg.items()}
    lsf = wt["CAO"] / (2.8 * wt["SIO2"] + 1.18 * wt["AL2O3"] + 0.65 * wt["FE2O3"])
    sr = wt["SIO2"] / (wt["AL2O3"] + wt["FE2O3"])
    ar = wt["AL2O3"] / wt["FE2O3"]
    free = 100.0 * f["S31"].get("CAO", 0.0) * M["CAO"] / clk
    so3_cao = 100.0 * f["S31"].get("CASO4", 0.0) * M["CAO"] / clk  # CaO bound as sulfate
    cao_eff = wt["CAO"] - free - so3_cao
    bogue = {"C3S": 4.071 * cao_eff - 7.600 * wt["SIO2"] - 6.718 * wt["AL2O3"] - 1.430 * wt["FE2O3"],
             "C3A": 2.650 * wt["AL2O3"] - 1.692 * wt["FE2O3"], "C4AF": 3.043 * wt["FE2O3"]}
    bogue["C2S"] = 2.867 * wt["SIO2"] - 0.7544 * bogue["C3S"]
    model = {p: 100.0 * f["S31"].get(p, 0.0) * comps[p]["molar_mass"] / clk for p in PHASES}
    print("clinker oxides, wt%: " + ", ".join(f"{o} {v:.2f}" for o, v in sorted(wt.items())))
    print(f"LSF {lsf:.3f}  SR {sr:.2f}  AR {ar:.2f}  free lime {free:.2f} wt%")
    print("phases, model (Bogue formula on the oxides): " + ", ".join(
        f"{p} {model[p]:.2f} ({bogue[p]:.2f})" for p in ("C3S", "C2S", "C3A", "C4AF")))

    # ---------------------------------------------------------------- material KPIs
    meal_dry = sum(n * comps[c]["molar_mass"] for c, n in f["S1"].items() if c != "H2O")
    for sid in ("S2", "S3", "S4"):
        meal_dry += sum(n * comps[c]["molar_mass"] for c, n in f[sid].items() if c != "H2O")
    kiln_feed = sum(n * comps[c]["molar_mass"] for c, n in f["S10"].items() if c != "H2O")
    carb = {c: sum(f[s].get(c, 0.0) for s in FRESH) for c in ("CACO3", "MGCO3", "AL2O3")}
    co2_calc = (carb["CACO3"] + carb["MGCO3"]) * 44.009 / clk * 1000
    co2_fuel = f["S14"]["C"] * 44.009 / clk * 1000
    co2_comb = f["S7"].get("CO2F", 0) * 44.009 / clk * 1000
    print(f"raw materials (dry) {meal_dry / clk:.3f} t/t; kiln feed (dry, with the dust) "
          f"{kiln_feed / clk:.3f} t/t; coal {coal / clk * 1000:.1f} kg/t, "
          f"{coal * LHV_COAL / clk:.0f} MJ/t")
    print(f"CO2 kg/t: calcination {co2_calc:.1f} (stack CO2 {f['S7']['CO2'] * 44.009 / clk * 1000:.1f}), "
          f"combustion {co2_comb:.1f} (coal {co2_fuel:.1f}, organic carbon {co2_comb - co2_fuel:.1f}); "
          f"coal {co2_fuel / (LHV_COAL * coal / clk / 1000.0):.1f} kg CO2/GJ")

    # ---------------------------------------------------------------- stack (D-007)
    st = f["S7"]
    dry = sum(n for c, n in st.items() if c in GAS and c != "H2O")
    o2dry = 100.0 * st["O2"] / dry
    vref = dry * VM * (21.0 - o2dry) / (21.0 - 10.0)  # Nm3/h dry at 10 % O2
    def mg(n_kmol, mw):
        return n_kmol * mw * 1e6 / vref
    print(f"stack: {dry * VM:.0f} Nm3/h dry at {o2dry:.1f} % O2 = {vref:.0f} Nm3/h at 10 % O2 "
          f"({vref / clk * 1000:.0f} Nm3/t); NOx (as NO2) {mg(st.get('NOX', 0), 46.0055):.0f}, "
          f"uncontrolled {mg(f['S33'].get('NOX', 0), 46.0055):.0f}; CO {mg(st.get('CO', 0), 28.010):.0f}; "
          f"NH3 {mg(st.get('NH3', 0), 17.031):.1f} mg/Nm3 at 10 % O2, dry")

    # ---------------------------------------------------------------- kiln-system energy balance (D-008)
    ins = {"S10": True, "S11": False, "S14": True, "S17": False, "S20": False, "S34": True}
    outs = {"S30": False, "S23": False, "S31": False}
    h_in = sum(enthalpy(f[s], temp(streams[s]), lw) for s, lw in ins.items())
    h_in += coal_correction(f["S14"], coal)
    h_out = sum(enthalpy(f[s], temp(streams[s]), lw) for s, lw in outs.items())
    al_meal = carb["AL2O3"] * M["AL2O3"]  # the raw materials' Al2O3, kg/h
    dehydration = ZS_AL2O3 * al_meal / 3600.0
    losses = WALL_LOSS * clk / 3600.0
    residual = h_in - h_out - dehydration - losses  # kW; > 0: too much coal
    # the next coal: one more kg/h of coal closes about 26.7 MJ (its LHV, plus the combustion air
    # it draws from the cooler, which then no longer leaves as warm exhaust, less its flue gas's
    # heat at the preheater exit): the secant of two rounds of propagate and this script, D-008
    coal_new = coal - residual * 3600.0 / 26700.0
    print(f"kiln system: in {per_t(h_in, clk):.0f}, out {per_t(h_out, clk):.0f}, dehydration "
          f"{per_t(dehydration, clk):.0f}, walls {per_t(losses, clk):.0f} MJ/t; residual "
          f"{residual:.1f} kW; coal {coal:.1f} -> {coal_new:.1f} kg/h")

    # heat terms per t (relative to 298.15 K), for DESIGN.md
    def sensible(sid, lw=False):
        return per_t(enthalpy(f[sid], temp(streams[sid]), lw) - enthalpy(f[sid], T0, lw), clk)
    calc_heat = per_t(sum(carb[c] * (sum(h_species(p, T0, False) for p in pr) - h_species(c, T0, False))
                          for c, pr in (("CACO3", ("CAO", "CO2")), ("MGCO3", ("MGO", "CO2")))) / 3600.0, clk)
    form_heat = per_t(clinker_formation(f["S31"]), clk)
    zs = (ZS_CAO * carb["CACO3"] * M["CAO"] + ZS_MGO * carb["MGCO3"] * M["MGO"]
          + ZS_AL2O3 * al_meal + ZS_SIO2 * ox["SIO2"] * M["SIO2"] + ZS_FE2O3 * ox["FE2O3"] * M["FE2O3"]) / clk
    print(f"theoretical heat: calcination {calc_heat:.0f} + dehydration {per_t(dehydration, clk):.0f} "
          f"+ phase formation {form_heat:.0f} = {calc_heat + per_t(dehydration, clk) + form_heat:.0f} MJ/t "
          f"(zur Strassen on the same clinker {zs:.0f})")
    print(f"losses MJ/t: exit gas and dust {sensible('S30'):.0f}, cooler exhaust {sensible('S23'):.0f}, "
          f"clinker {sensible('S31'):.0f}, walls {per_t(losses, clk):.0f}")

    # ---------------------------------------------------------------- cooler and raw mill checks
    q1 = enthalpy(f["S28"], temp(streams["S28"])) - enthalpy(f["S28"], temp(streams["S31"]))
    # the cooler's air side: the exhaust air at SRC-2's 285 C; the secondary and tertiary air
    # leave at the one temperature that closes the cooler (its wall loss counted)
    t_air = temp(streams["S20"])
    avail = q1 - COOLER_WALL * clk / 3600.0 - (enthalpy(f["S23"], temp(streams["S23"]))
                                                - enthalpy(f["S23"], t_air))
    lo, hi = 400.0, 1700.0
    for _ in range(60):
        t_rec = 0.5 * (lo + hi)
        gain = sum(enthalpy(f[s], t_rec) - enthalpy(f[s], t_air) for s in ("S21", "S22"))
        lo, hi = (t_rec, hi) if gain < avail else (lo, t_rec)
    nm3 = {s: sum(f[s].values()) * VM / clk for s in ("S20", "S21", "S22", "S23", "S17", "S11")}
    print(f"cooler: clinker gives {q1:.0f} kW; secondary and tertiary air at {t_rec:.1f} K "
          f"({t_rec - 273.15:.0f} C; CEMCAP 1137 and 1086 C); air Nm3/kg clinker: cooling "
          f"{nm3['S20']:.2f}, secondary {nm3['S21']:.2f}, tertiary {nm3['S22']:.2f}, exhaust "
          f"{nm3['S23']:.2f} (CEMCAP 1.84, 0.23, 0.58, 1.03); primary {nm3['S17']:.3f}, preheater "
          f"false air {nm3['S11']:.3f}")
    rm_in = sum(enthalpy(f[s], temp(streams[s]), s != "S30" and s != "S5")
                for s in ("S1", "S2", "S3", "S4", "S5", "S30"))
    # the mill's outlet: the meal with its moisture (liquid) and the gas, at one temperature
    def rm_out(t):
        meal = {c: n for c, n in f["S10"].items()}
        gas = {c: n for c, n in f["S7"].items()}
        return enthalpy(meal, t, True) + enthalpy(gas, t)
    lo, hi = 300.0, 600.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if rm_out(mid) < rm_in else (lo, mid)
    print(f"raw mill: adiabatic outlet {mid:.1f} K ({mid - 273.15:.0f} C) without the mill's power; "
          f"CEMCAP 130 C")

    # ---------------------------------------------------------------- outputs
    elec = ELEC_KWH_T * clk / 1000.0  # kW
    result = {"S14": {"flow": round(coal_new, 1)}, "Q1": {"duty": round(q1, 1)},
              "S21": {"temperature": round(t_rec, 2)}, "S22": {"temperature": round(t_rec, 2)}}
    for pid, share in ELEC_SHARES.items():
        result[pid] = {"duty": round(elec * share, 1)}
    for k in sorted(result):
        print(k, result[k])
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": result}}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
