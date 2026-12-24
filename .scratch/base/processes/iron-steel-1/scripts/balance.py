"""What core cannot calculate in the integrated steelworks (DESIGN.md D-005 to D-011, L-1).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml: the
burden, reductants, blast, oxygen, scrap and fluxes by design specifications, the conversion steps
of process/reactions.yaml (sinter strand, raceway, shaft, bosh, converter, combustion), the
separators' splits and the gas splits. This script reads the streams propagate wrote and gives what
core has no model for:

- the hot stoves (D-009): the heat that takes the cold blast S13 to the hot blast S14 (energy
  stream Q1) and the BF gas whose lower heating value, at the stoves' efficiency, supplies it: the
  target of the design specification `stove-gas` (S22). Run propagate and this script in turn
  until the target no longer changes (it prints the change);
- the power plant and the electrical bus (D-010): the generation P1 at the boiler's electrical
  efficiency from the LHV of the mixed works gas S45, the own use P2 to P4 from the BREF's
  specific electricity, and the export P5;
- checks (D-005 to D-008): the energy balances of the sinter strand, the blast furnace and the
  converter (the residual is the heat lost through walls and cooling water), the top gas and the
  BOF gas against the BREF, the reducing agent rate, the metal and slag compositions, the CO2 per
  stack, and the sinter waste gas volume behind the spec `sinter-air`.

Energy basis: enthalpies with formation at 298.15 K from the NASA Glenn polynomials (McBride,
Gordon and Reno 1993) that Cantera ships (nasa_condensed.yaml for the condensed species,
gri30.yaml for the gases): hot metal and steel as liquid iron (Fe(L)) with graphite and liquid
silicon, slags as their solid oxides at the tapping temperature (no heat of fusion: L-1). Coke and
coal are their elements (graphite, H2, O2, N2) with their moisture and ash: the heat of formation of
the coal itself is neglected (ASSUMED, a few per cent of its heating value).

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
STOVE_EFF = 0.80  # D-009: heat to the blast per LHV of the BF gas burnt, ASSUMED
PP_EFF = 0.35  # D-010: net electrical efficiency of the gas-fired boiler and steam turbine,
#                inside 24 to 41 % for existing plants (Iron and Steel BREF Table 2.1), ASSUMED
EL_SINTER = 123.5  # MJ/t sinter: midpoint of 92 to 155 (BREF Table 3.2), our choice
EL_BF = 268.0  # MJ/t HM: weighted average (BREF Table 6.1)
EL_BOF = 125.5  # MJ/t LS: midpoint of 35 to 216 (BREF Table 7.3), our choice
SINTER_GAS_NM3 = 2100.0  # Nm3/t sinter, the average of BREF Table 3.4 note 1

_COND = {s.name: s for s in ct.Species.list_from_file("nasa_condensed.yaml")}
_GAS = {s.name: s for s in ct.Species.list_from_file("gri30.yaml")}
SOLID = {"FE2O3": "Fe2O3(s)", "FEO": "FeO(s)", "AL2O3": "AL2O3(a)", "CAO": "CaO(s)",
         "MGO": "MgO(s)", "CACO3": "CaCO3(caL)", "MGCO3": "MgCO3(s)", "C": "C(gr)"}
GAS = {"CO": "CO", "CO2": "CO2", "H2": "H2", "H2O": "H2O", "N2": "N2", "O2": "O2", "AR": "AR",
       "CH4": "CH4"}
LIQUID_METAL = {"FE": "Fe(L)", "SI": "Si(L)", "C": "C(gr)"}


def _h(sp, t: float) -> float:
    return sp.thermo.h(t) / 1000.0  # kJ/kmol


def h_species(cid: str, t: float, molten: bool = False) -> float:
    """kJ/kmol with the formation enthalpy at 298.15 K; molten: the metal of hot metal or steel
    (liquid iron and silicon, dissolved carbon as graphite)."""
    if molten and cid in LIQUID_METAL:
        return _h(_COND[LIQUID_METAL[cid]], t)
    if cid == "FE":
        return _h(_COND["Fe(a)" if t < 1184.0 else "Fe(c)"], t)
    if cid == "SI":
        return _h(_COND["Si(cr)"], t)
    if cid == "SIO2":
        return _h(_COND["SiO2(Lqz)" if t < 847.0 else "SiO2(hqz)"], t)
    if cid in SOLID:
        return _h(_COND[SOLID[cid]], t)
    return _h(_GAS[GAS[cid]], t)


def load():
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in mat["components"]}
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    specs = {s["id"]: s for s in fs.get("specs", [])}
    return fs, comps, streams, specs


def kmol(stream, comps) -> dict[str, float]:
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow / mw * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 0}


def kgc(stream, comps) -> dict[str, float]:
    return {c: n * comps[c]["molar_mass"] for c, n in kmol(stream, comps).items()}


def kg(stream) -> float:
    return stream["state"]["design"]["flow"]["value"]


def temp(stream) -> float:
    return stream["state"]["design"]["temperature"]["value"]


def enthalpy(flows: dict[str, float], t: float, molten: bool = False) -> float:
    """kW for kmol/h at t."""
    return sum(n * h_species(c, t, molten) for c, n in flows.items()) / 3600.0


LHV = {  # kJ/kmol at 298.15 K, water as vapour, from the same NASA data
    "CO": h_species("CO", T0) + 0.5 * h_species("O2", T0) - h_species("CO2", T0),
    "H2": h_species("H2", T0) + 0.5 * h_species("O2", T0) - h_species("H2O", T0),
    "CH4": h_species("CH4", T0) + 2 * h_species("O2", T0) - h_species("CO2", T0)
    - 2 * h_species("H2O", T0),
}


def lhv_kw(flows: dict[str, float]) -> float:
    return sum(flows.get(c, 0.0) * v for c, v in LHV.items()) / 3600.0


def dry_fractions(flows: dict[str, float]) -> dict[str, float]:
    gas = {c: n for c, n in flows.items() if c in GAS and c != "H2O"}
    tot = sum(gas.values())
    return {c: n / tot for c, n in gas.items()}


def main() -> None:
    fs, comps, s, specs = load()
    f = {k: kmol(v, comps) for k, v in s.items() if "flow" in v.get("state", {}).get("design", {})}
    m = {k: kgc(v, comps) for k, v in s.items() if k in f}
    t_ls = kg(s["S35"]) / 1000.0  # t/h crude steel
    t_hm = kg(s["S19"]) / 1000.0  # t/h hot metal
    t_si = kg(s["S7"]) / 1000.0  # t/h sinter

    # ---------------------------------------------------------------- hot stoves (D-009)
    q_blast = enthalpy(f["S14"], temp(s["S14"])) - enthalpy(f["S13"], temp(s["S13"]))
    lhv_bfg = lhv_kw(f["S21"]) / kg(s["S21"])  # kW per kg/h of BF gas
    stove_gas = q_blast / STOVE_EFF / lhv_bfg
    old = specs["stove-gas"]["target"]["value"]
    flue_loss = enthalpy(f["S24"], temp(s["S24"])) - enthalpy(f["S24"], T0) if "S24" in f else 0.0
    print(f"stoves: blast heat {q_blast:.0f} kW ({q_blast * 3.6 / t_hm:.0f} MJ/t HM); BF gas to the "
          f"stoves {stove_gas:.0f} kg/h (spec target {old:.0f}, change {stove_gas - old:+.0f}); "
          f"fuel {q_blast / STOVE_EFF * 3.6 / t_hm:.0f} MJ/t HM; flue gas sensible heat "
          f"{flue_loss * 3.6 / t_hm:.0f} MJ/t HM of the {q_blast * (1 / STOVE_EFF - 1) * 3.6 / t_hm:.0f} lost")

    # ---------------------------------------------------------------- blast furnace (D-006)
    bf_in = sum(enthalpy(f[k], temp(s[k])) for k in ("S7", "S9", "S10", "S11", "S12", "S14", "S15"))
    bf_out = (enthalpy(f["S19"], temp(s["S19"]), molten=True) + enthalpy(f["S20"], temp(s["S20"]))
              + enthalpy(f["S21"], temp(s["S21"])))
    bf_loss = bf_in - bf_out
    top = dry_fractions(f["S21"])
    eta_co = f["S21"]["CO2"] / (f["S21"]["CO2"] + f["S21"]["CO"])
    top_nm3 = sum(n for c, n in f["S21"].items() if c != "H2O") * VM / t_hm
    hm = {c: v / kg(s["S19"]) for c, v in m["S19"].items()}
    slag = {c: v / kg(s["S20"]) for c, v in m["S20"].items()}
    blast_nm3 = (sum(f["S13"].values()) + sum(f["S15"].values())) * VM / t_hm
    o2_blast = (f["S13"].get("O2", 0) + f["S15"]["O2"]) / (sum(f["S13"].values()) + f["S15"]["O2"])
    coke = kg(s["S11"]) / t_hm
    pci = kg(s["S12"]) / t_hm
    print(f"blast furnace: {t_hm:.1f} t/h hot metal; coke {coke:.1f} + coal {pci:.1f} = {coke + pci:.1f} "
          f"kg/t HM; burden sinter {t_si * 1000 / t_hm:.0f}, pellets {kg(s['S9']) / t_hm:.0f}, lump "
          f"{kg(s['S10']) / t_hm:.0f} kg/t HM")
    print(f"  blast {blast_nm3:.0f} Nm3/t HM at {o2_blast * 100:.1f} % O2 (oxygen "
          f"{kg(s['S15']) / t_hm:.1f} kg/t HM)")
    print("  hot metal wt%: " + ", ".join(f"{c} {v * 100:.2f}" for c, v in hm.items()))
    print(f"  slag {kg(s['S20']) / t_hm:.0f} kg/t HM, wt%: "
          + ", ".join(f"{c} {v * 100:.2f}" for c, v in slag.items()))
    print(f"  top gas {top_nm3:.0f} Nm3/t HM dry, vol% dry: "
          + ", ".join(f"{c} {v * 100:.1f}" for c, v in top.items())
          + f"; eta-CO {eta_co:.3f}; LHV {lhv_kw(f['S21']) * 3.6 / t_hm:.0f} MJ/t HM, "
          f"{lhv_kw(f['S21']) * 3600 / (top_nm3 * t_hm) / 1000:.2f} MJ/Nm3 dry")
    print(f"  energy balance: in {bf_in * 3.6 / t_hm:.0f}, out {bf_out * 3.6 / t_hm:.0f} MJ/t HM "
          f"(enthalpies with formation); residual (walls, staves, cooling water) "
          f"{bf_loss * 3.6 / t_hm:.0f} MJ/t HM")

    # ---------------------------------------------------------------- sinter strand (D-005)
    sn_in = sum(enthalpy(f[k], temp(s[k])) for k in ("S1", "S2", "S3", "S4", "S5"))
    sn_out = enthalpy(f["S7"], temp(s["S7"])) + enthalpy(f["S8"], temp(s["S8"]))
    gas_nm3 = sum(f["S8"].values()) * VM / t_si
    rho = kg(s["S8"]) / (sum(f["S8"].values()) * VM)
    print(f"sinter: {t_si:.1f} t/h; ore {kg(s['S1']) / t_si:.0f}, limestone {kg(s['S2']) / t_si:.1f}, "
          f"breeze {kg(s['S3']) / t_si:.1f} kg/t sinter; waste gas {gas_nm3:.0f} Nm3/t (target "
          f"{SINTER_GAS_NM3:.0f}; mass ratio for it {SINTER_GAS_NM3 * rho / 1000:.4f}), CO "
          f"{m['S8'].get('CO', 0) / t_si:.1f} kg/t, CO2 {m['S8'].get('CO2', 0) / t_si:.0f} kg/t; "
          f"residual heat {(sn_in - sn_out) * 3.6 / t_si:.0f} MJ/t sinter")
    sinter = {c: v / kg(s["S7"]) for c, v in m["S7"].items()}
    print("  sinter wt%: " + ", ".join(f"{c} {v * 100:.2f}" for c, v in sinter.items())
          + f"; Fe {sinter.get('FE2O3', 0) * 2 * 55.845 / 159.687 * 100:.1f} %, CaO/SiO2 "
          f"{sinter['CAO'] / sinter['SIO2']:.2f}")

    # ---------------------------------------------------------------- converter (D-008)
    bof_in = (enthalpy(f["S19"], temp(s["S19"]), molten=True)
              + sum(enthalpy(f[k], temp(s[k])) for k in ("S26", "S27", "S28", "S29", "S30")))
    bof_out = (enthalpy(f["S33"], temp(s["S33"]), molten=True) + enthalpy(f["S36"], temp(s["S36"]))
               + enthalpy(f["S37"], temp(s["S37"])))
    bofg = dry_fractions(f["S37"])
    bofs = {c: v / kg(s["S36"]) for c, v in m["S36"].items()}
    o2_nm3 = f["S28"]["O2"] * VM / t_ls
    print(f"converter: hot metal {kg(s['S19']) / t_ls:.0f}, scrap {kg(s['S26']) / t_ls:.0f}, lime "
          f"{kg(s['S27']) / t_ls:.1f} kg/t LS, oxygen {o2_nm3:.1f} Nm3/t LS; slag "
          f"{kg(s['S36']) / t_ls:.1f} kg/t LS, CaO/SiO2 {bofs['CAO'] / bofs['SIO2']:.2f}, wt%: "
          + ", ".join(f"{c} {v * 100:.1f}" for c, v in bofs.items()))
    print(f"  raw gas {sum(f['S37'].values()) * VM / t_ls:.1f} Nm3/t LS, vol%: "
          + ", ".join(f"{c} {v * 100:.1f}" for c, v in bofg.items())
          + f"; recovered {lhv_kw(f['S38']) * 3.6 / t_ls:.0f} MJ/t LS (LHV), flared "
          f"{lhv_kw(f['S39']) * 3.6 / t_ls:.0f} MJ/t LS; LHV {lhv_kw(f['S37']) * 3600 / (sum(f['S37'].values()) * VM) / 1000:.2f} MJ/Nm3")
    print(f"  energy balance: residual (losses; a surplus could melt more scrap) "
          f"{(bof_in - bof_out) * 3.6 / t_ls:.0f} MJ/t LS")

    # ---------------------------------------------------------------- power plant (D-010)
    fuel = lhv_kw(f["S45"])
    p1 = PP_EFF * fuel
    p2 = EL_SINTER * t_si / 3.6
    p3 = EL_BF * t_hm / 3.6
    p4 = EL_BOF * t_ls / 3.6
    p5 = p1 - p2 - p3 - p4
    print(f"power plant: works gas {fuel * 3.6 / t_ls:.0f} MJ/t LS (surplus BF gas "
          f"{lhv_kw(f['S25']) * 3.6 / t_ls:.0f}, BOF gas {lhv_kw(f['S38']) * 3.6 / t_ls:.0f}); gross "
          f"{p1 / t_ls:.0f} kWh/t LS; own use sinter {p2 / t_ls:.1f}, BF {p3 / t_ls:.1f}, BOF "
          f"{p4 / t_ls:.1f}; export {p5 / t_ls:.0f} kWh/t LS")

    # ---------------------------------------------------------------- carbon and CO2 (D-012)
    stacks = {"S8": "sinter", "S24": "stoves", "S47": "power plant", "S41": "flare", "S44": "ladle heaters"}
    co2 = {v: m[k].get("CO2", 0.0) / t_ls for k, v in stacks.items()}
    co = {v: m[k].get("CO", 0.0) / t_ls for k, v in stacks.items()}
    print("CO2 kg/t LS by stack: " + ", ".join(f"{k} {v:.0f}" for k, v in co2.items())
          + f"; total {sum(co2.values()):.0f}; CO {sum(co.values()):.1f} kg/t LS")
    c_in = sum(m[k].get("C", 0.0) for k in ("S3", "S11", "S12", "S26")) \
        + sum(m[k].get("CH4", 0.0) * 12.011 / 16.043 for k in ("S4", "S42")) \
        + sum(m[k].get("CACO3", 0.0) * 12.011 / 100.086 + m[k].get("MGCO3", 0.0) * 12.011 / 84.313
              for k in ("S2", "S27"))
    c_out = m["S35"].get("C", 0.0) + sum(m[k].get("CO2", 0) * 12.011 / 44.009 + m[k].get("CO", 0)
                                         * 12.011 / 28.010 for k in stacks)
    print(f"carbon: in {c_in / t_ls:.1f}, out {c_out / t_ls:.1f} kg C/t LS")
    print(f"ratios: hot metal {t_hm / t_ls:.3f} t/t LS, sinter {t_si / t_ls:.3f} t/t LS, coke "
          f"{(kg(s['S11']) + kg(s['S3'])) / t_ls:.0f} kg/t LS (BF {kg(s['S11']) / t_ls:.0f} + breeze "
          f"{kg(s['S3']) / t_ls:.0f}), pellets {kg(s['S9']) / t_ls:.0f}, oxygen "
          f"{(kg(s['S15']) + kg(s['S28'])) / t_ls:.1f} kg/t LS")

    # ---------------------------------------------------------------- allocation (D-013)
    # exergy of the steel: the Gibbs energy its iron releases when it returns to hematite
    # (Fe + 3/4 O2 -> 1/2 Fe2O3 at 298.15 K, NASA data); the exergies of O2 and Fe2O3 in the
    # reference environment (a few kJ/mol) are neglected; electricity is work, 3.6 MJ/kWh
    g = {k: _h(sp, T0) - T0 * sp.thermo.s(T0) / 1000.0 for k, sp in
         (("Fe", _COND["Fe(a)"]), ("Fe2O3", _COND["Fe2O3(s)"]), ("O2", _GAS["O2"]))}  # kJ/kmol
    ex_fe = -(0.5 * g["Fe2O3"] - g["Fe"] - 0.75 * g["O2"]) / 55.845  # kJ/kg Fe
    ex_steel = ex_fe * m["S35"].get("FE", 0.0) / t_ls / 1000.0  # MJ/t LS
    ex_el = p5 / t_ls * 3.6  # MJ/t LS
    share_el = ex_el / (ex_steel + ex_el)
    print(f"exergy: iron {ex_fe / 1000:.3f} MJ/kg; steel {ex_steel:.0f} MJ/t LS, exported electricity "
          f"{ex_el:.0f} MJ/t LS; shares steel {1 - share_el:.4f}, electricity {share_el:.4f}")

    result = {"Q1": {"duty": round(q_blast, 1)}, "P1": {"duty": round(p1, 1)},
              "P2": {"duty": round(p2, 1)}, "P3": {"duty": round(p3, 1)}, "P4": {"duty": round(p4, 1)},
              "P5": {"duty": round(p5, 1)}}
    for k in sorted(result):
        print(k, result[k])
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": result}}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
