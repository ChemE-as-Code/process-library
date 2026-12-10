"""Writes lca/lca.yaml and lca/factors.yaml of cyanocobalamin-1 (DESIGN.md D-011, D-012). The
foreground comes from the flowsheet; what the flowsheet does not carry (GMP facility utilities,
the activated-sludge treatment of the effluent, the steam-in-place, resins) is computed here per year or
per batch from ASSUMED parameters. Every background factor is a PROXY or ESTIMATE with its basis:
no licensed database is used. Run from the process folder: python scripts/b12_lca.py"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
import b12_build as b  # noqa: E402
import b12_calc as c  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BATCHES, HOURS = c.BATCHES, c.HOURS


def wt(path, text):
    Path(path).write_bytes(text.replace("\r\n", "\n").encode("utf-8"))


class D(yaml.SafeDumper):
    pass


D.add_representer(dict, lambda d, data: d.represent_mapping("tag:yaml.org,2002:map", data.items()))
D.ignore_aliases = lambda self, data: True

# ---- what the flowsheet does not carry ---------------------------------------------------------
GMP_AREA_M2, GMP_H_M, ACH, AIR_M3S = c.GMP_AREA_M2, c.GMP_H_M, c.ACH, c.AIR_M3S   # finishing suite: cyanidation to packing, grade D/C, 20 air changes per hour (FDA 2004 floor, core ADR 0093)
SFP = 1500.0                                # W per m3/s per fan (core ADR 0093 fixture value, ASSUMED)
FAN_KWH = SFP * AIR_M3S * 2 * HOURS / 1000
HDH = c.HDH                                 # K h per year below 18 C, cold continental climate, ASSUMED
HEAT_KWH = c.GMP_HEAT_KWH_YEAR              # 1.23 kJ/(m3 K) (ASHRAE via ADR 0093), 50 % heat recovery ASSUMED
COOL_KWH = 0.3 * FAN_KWH                    # cooling and humidification, ASSUMED
WFI_M3_BATCH, WFI_KWH_KG = 20.0, 0.03       # WFI per batch, vapour compression, both ASSUMED
SIP_KWH_BATCH = c.SIP_KWH_BATCH                      # steam-in-place of one 120 m3 fermenter and its lines, ASSUMED (3 t of steel x 0.5 kJ/kgK x 120 K plus condensate losses, 10 GJ)
_FS = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text())
_MATS = {x["id"]: x["molar_mass"] for x in yaml.safe_load((ROOT / "process/materials.yaml").read_text())["components"]}
PROD_YEAR = [x for x in _FS["streams"] if x["to"] == "B12P.in"][0]["state"]["design"]["flow"]["value"] * HOURS   # kg/a of dried product (flowsheet S58, as solved)


def _state(sid):
    return [x for x in _FS["streams"] if x["id"] == sid][0]["state"]["design"]


def _kgh(port):
    """kg/h by component of the solved stream at `port` (block.port)."""
    st = _state(b.IDX[port])
    f, cc = st["flow"]["value"], st["composition"]
    v = cc["values"]
    if cc["basis"] == "mole_fraction":
        t = sum(x * _MATS[k] for k, x in v.items())
        return {k: f * x * _MATS[k] / t for k, x in v.items()}
    return {k: f * x for k, x in v.items()}


def _kw(port):
    return _state(b.IDX[port])["duty"]["value"]


def _eff_cod():
    """COD (kg per batch) of the digester effluent read from the solved flowsheet."""
    mats = _MATS
    kg = _kgh("GS401.liq")
    cod = 0.0
    for k, m in kg.items():
        form = c.F.get("B12" if k == "B12S" else k)
        if not form or k in ("H2O", "CO2", "CH4", "NH3", "NACNO", "COCL", "NH4CL", "DAP", "NAOH", "ASH", "O2", "N2", "H2SO4", "NA2SO4"):
            continue
        a = c.atoms(form)
        cod += m / mats[k] * (a.get("C", 0) + a.get("H", 0) / 4 - a.get("O", 0) / 2 - 0.75 * a.get("N", 0)) * 31.998
    return cod / c.F_YEAR


def _carbon(node):
    """kg of carbon per kg of the flowsheet feed or product `node`, from the formulas of the
    compositions of its streams (the ash lump carries none)."""
    kg_c, kg = _carbon_kgh(node)
    return kg_c / kg if kg else 0.0


def _carbon_kgh(node):
    """(kg/h of carbon, kg/h) of the streams of the flowsheet feed or product `node`."""
    by = _carbon_by_component(node)
    return sum(v for k, v in by.items() if k != "_kg"), by["_kg"]


def _carbon_by_component(node):
    """kg/h of carbon by component of the streams of `node`, and their total flow as `_kg`."""
    out = {"_kg": 0.0}
    for s in _FS["streams"]:
        if node not in (s["from"].split(".")[0], s["to"].split(".")[0]):
            continue
        st = s["state"]["design"]
        if "composition" not in st or "flow" not in st:
            continue
        f, cc = st["flow"]["value"], st["composition"]
        v = cc["values"]
        if cc["basis"] == "mole_fraction":
            t = sum(x * _MATS[k] for k, x in v.items())
            v = {k: x * _MATS[k] / t for k, x in v.items()}
        for k, x in v.items():
            form = c.F.get("B12" if k == "B12S" else k)
            out["_kg"] += f * x
            if form:
                out[k] = out.get(k, 0.0) + f * x * c.atoms(form).get("C", 0.0) * 12.011 / _MATS[k]
    return out


COD_KG_BATCH = round(_eff_cod(), 1)         # of the digester effluent, element-based COD of its organics
RES_KG_CO = 4.0


def _element_kgh(port, el):
    """kg/h of element `el` in the solved stream at `port`, from the formulas (lumps by their
    elemental composition are left out: they carry no N or P in this entry)."""
    tot = 0.0
    for k, kg in _kgh(port).items():
        form = c.F.get("B12" if k == "B12S" else k)
        if form:
            tot += kg / _MATS[k] * c.atoms(form).get(el, 0.0) * {"N": 14.007, "P": 30.974, "Co": 58.933}[el]
    return tot


# ---- treatment of the digester effluent (D-010) -------------------------------------------------
# An activated-sludge plant with nitrification and pre-denitrification (MLE) and simultaneous
# phosphorus precipitation with ferric chloride, at the library utility's sourced method
# (utility-wwtp DESIGN D-005, D-007, D-008), scaled to this effluent's loads, not to a volume: its
# COD (48 g/L) and nitrogen (7.9 g/L) are about 100 times a municipal influent's. ASSUMED design:
EFF_N = _element_kgh("GS401.liq", "N") * HOURS        # kg N/a into the treatment (all forms)
EFF_P = _element_kgh("GS401.liq", "P") * HOURS        # kg P/a
EFF_CO = _element_kgh("GS401.liq", "Co") * HOURS      # kg Co/a
EFF_COD = COD_KG_BATCH * BATCHES                      # kg COD/a
EFF_M3 = sum(_kgh("GS401.liq").values()) * HOURS / 1000.0   # m3/a at 1000 kg/m3, ASSUMED
SLUDGE_COD = 0.35        # share of the COD leaving as waste sludge: observed yield 0.25 kg VSS/kg COD x 1.42 kg COD/kg VSS, ASSUMED
N_REMOVAL = 0.85         # nitrogen nitrified and denitrified (MLE with internal recycle; COD/N about 6 is enough carbon), ASSUMED
P_REMOVAL = 0.90         # phosphorus precipitated, ASSUMED
O2_PER_KWH = float(os.environ.get("B12_O2_PER_KWH", 1.386))   # kg O2 per kWh of aeration: BSM1's own steady state (utility-wwtp D-007); sensitivity 1.0-2.0
PUMP_KWH_M3 = 0.057      # recycle pumps, mixers and lift per m3 (utility-wwtp D-007: 0.034 + 0.023)
FE_PER_P = 2.0           # mol Fe per mol P removed (US EPA Nutrient Control Design Manual 2010, utility-wwtp D-008)
EF_N2O_PLANT = 0.016     # kg N2O-N per kg N into a centralised aerobic plant (IPCC 2019 Refinement, utility-wwtp D-005); range 0.00016-0.045
EF_N2O_EFFLUENT = 0.005  # kg N2O-N per kg N discharged (IPCC 2019, as utility-wwtp D-005)
B0 = 0.25                # kg CH4 per kg COD (IPCC 2019 Table 6.2)
MCF = float(os.environ.get("B12_MCF", 0.03))   # aerobic treatment: utility-wwtp D-005's choice (IPCC 2019 gives 0 for a well-managed aerobic plant, up to 0.09 for an overloaded one); sensitivity 0-0.09
N_IN_VSS = 14.007 / 113.11   # kg N per kg VSS, biomass as C5H7NO2
P_IN_VSS = 0.02          # kg P per kg VSS, about a fifth of the nitrogen, ASSUMED
GWP_N2O = 273.0          # kg CO2e per kg N2O, IPCC AR6 GWP100 (as ipcc2021-gwp100)
F_FECL3 = 0.6            # kg CO2e per kg FeCl3 (anhydrous), ASSUMED (see the factor ferric-chloride)
EF_N2O_PLANT = float(os.environ.get("B12_EF_N2O", EF_N2O_PLANT))   # sensitivity (scripts/sensitivity.py)
VSS_KG = SLUDGE_COD * EFF_COD / 1.42                      # kg/a of waste sludge (VSS)
N_ASSIM = min(N_IN_VSS * VSS_KG, EFF_N)                   # nitrogen taken up into the sludge
P_ASSIM = min(P_IN_VSS * VSS_KG, EFF_P)                   # phosphorus taken up into the sludge
N_REMOVED = N_REMOVAL * (EFF_N - N_ASSIM)                 # nitrified and denitrified
N_DISCHARGED = EFF_N - N_ASSIM - N_REMOVED
O2_KG = EFF_COD * (1 - SLUDGE_COD) - 2.86 * N_REMOVED + 4.57 * N_REMOVED   # carbonaceous demand less the denitrification's credit plus nitrification
WWT_KWH = O2_KG / O2_PER_KWH + PUMP_KWH_M3 * EFF_M3
FECL3_KG = FE_PER_P * P_REMOVAL * (EFF_P - P_ASSIM) / 30.974 * 162.2   # the phosphorus the sludge does not take up
N2O_KG = (EF_N2O_PLANT * EFF_N + EF_N2O_EFFLUENT * N_DISCHARGED) * 44.013 / 28.014
CH4_WWT_KG = B0 * MCF * EFF_COD * (1 - SLUDGE_COD)
WWT_DIRECT = N2O_KG * GWP_N2O + CH4_WWT_KG * 27.0        # kg CO2e/a of the plant's own N2O and CH4 (biogenic)
F_EFFLUENT = WWT_DIRECT / (EFF_M3 * 1000.0)              # kg CO2e per kg of effluent

HEATF = "heat-biogas" if c.STEAM == "biogas" else "heat-site"
# ---- who supplies the finishing-suite air heating and the steam-in-place (D-010) ---------------
# b12_build.py sizes the boiler's share of the biogas at an ASSUMED 90 % efficiency for all site heat;
# core's calculated boiler duty (BG101.q: ideal gases, flue gas at 420 K, no radiation or blowdown
# loss) is what the model delivers. The boiler heat the flowsheet does not use, then the surplus
# biogas fired at the same kWh per kg of methane, supply the GMP air heating and the steam-in-place;
# any shortfall is purchased natural-gas steam, and any surplus biogas left is flared.
LHV_KWH_KG = b.LHV / 16.043 / 3.6                 # kWh per kg CH4 (b12_build.LHV, from the ideal-gas formation enthalpies)
UNBURNT = 0.01                                    # share of the methane left unburnt (reaction BOIL, conversion 0.99)
GWP_CH4_BIO = 27.0                                # kg CO2e per kg biogenic CH4, IPCC AR6 GWP100 (as ipcc2021-gwp100)
CH4_DIGESTER, CH4_FIRED, CH4_SURPLUS = _kgh("SPB.in")["CH4"], _kgh("SPB.bg")["CH4"], _kgh("SPB.ex")["CH4"]   # kg/h
Q_BOILER = _kw("BG101.q")                                                      # kW, core's conversion duty
Q_USED = sum(_kw(p) for p in b.IDX if p.startswith("BGS.")) if c.STEAM == "biogas" else 0.0
YIELD = Q_BOILER / CH4_FIRED if CH4_FIRED > 0 else 0.0                         # kWh of heat per kg CH4 fired
EFF_CALC = YIELD / LHV_KWH_KG
DEMAND = HEAT_KWH + SIP_KWH_BATCH * BATCHES                                     # kWh/a
EXCESS = (Q_BOILER - Q_USED) * HOURS                                           # kWh/a the flowsheet does not use (negative: a deficit)
FROM_BOILER = min(max(EXCESS, 0.0), DEMAND)
NEED = DEMAND - FROM_BOILER + max(-EXCESS, 0.0)
FROM_SURPLUS = min(YIELD * CH4_SURPLUS * HOURS, NEED)
PURCHASED = NEED - FROM_SURPLUS
CH4_LEFT = max(CH4_SURPLUS * HOURS - (FROM_SURPLUS / YIELD if YIELD else 0.0), 0.0)   # kg/a of methane still surplus
CREDIT_LEFT = CH4_LEFT * 50.0 / 3.6 * 0.90 * (94.6 / 1000 * 3.6 / 0.85) / PROD_YEAR   # hypothetical coal-steam credit, kg CO2e per kg, NOT in the result
# Fossil carbon (D-011): the acetone make-up, the DMBI and the cyanide. The DMBI and the cyanide
# carbon (9 + 1 of the 63 carbons of cyanocobalamin, 9 of the 62 of hydroxocobalamin) partly leave
# in the product. The effluent is declared biogenic: its fossil residue (the 10 % of the acetone the
# digester leaves, the DMBI) is charged as fossil CO2 as if mineralised in the activated-sludge treatment
# (ASSUMED). The rest of the fossil carbon is charged through the gas: core's single well-mixed pool
# gives every CO2 and CH4 emission the same fossil share (the stack, the off-gas, the fugitive gas),
# and the surplus biogas fired for the GMP heat carries its share in that heat's factor.
FOSSIL_SHARE = {"ACE": 1.0, "DMBI": 1.0, "NACN": 1.0, "NACNO": 1.0, "B12": 10 / 63, "B12S": 10 / 63, "HOCBL": 9 / 62}
_C_IN = sum(_carbon_kgh(f["id"])[0] for f in _FS["feeds"])
_FOSSIL_IN = sum(_carbon_kgh(n)[0] for n in ("ACEF", "DMBF", "NACNF"))
_P = _carbon_by_component("B12P")
_C_PROD = sum(v for k, v in _P.items() if k != "_kg")
_FOSSIL_PROD = sum(v * FOSSIL_SHARE.get(k, 0.0) for k, v in _P.items() if k != "_kg")
_C_EFF = _carbon_kgh("EFF")[0]
FOSSIL_GAS = (_FOSSIL_IN - _FOSSIL_PROD) / (_C_IN - _C_PROD - _C_EFF)        # fossil share of the carbon leaving as gas
B12P_BIOGENIC = 1 - _FOSSIL_PROD / _C_PROD
_C_BGX = _carbon_kgh("BGX")[0]
F_SURPLUS_FOSSIL = FOSSIL_GAS * _C_BGX * 44.01 / 12.011 / (YIELD * CH4_SURPLUS) if YIELD and CH4_SURPLUS else 0.0   # kg fossil CO2 per kWh
F_SURPLUS_HEAT = (UNBURNT * GWP_CH4_BIO / YIELD if YIELD else 0.0) + F_SURPLUS_FOSSIL   # kg CO2e per kWh: the unburnt methane and the fossil CO2 of the surplus fired
# The surplus biogas the site heat does not need is flared on site, never vented or exported: its
# unburnt methane and its share of the fossil carbon are charged per kg of its methane, so that every
# kg of the surplus is charged whether fired for heat or flared (no credit for the heat of either).
FLARE_SLIP = float(os.environ.get("B12_FLARE_SLIP", 0.02))   # methane left unburnt: US EPA's 98 % destruction for a properly operated flare (AP-42 ch. 13.5), ASSUMED; sensitivity 0.5-10 %
F_FLARE_FOSSIL = FOSSIL_GAS * _C_BGX * 44.01 / 12.011 / CH4_SURPLUS / LHV_KWH_KG if CH4_SURPLUS else 0.0   # kg fossil CO2 per kWh (LHV) of the methane flared
F_FLARE = FLARE_SLIP * GWP_CH4_BIO / LHV_KWH_KG + F_FLARE_FOSSIL   # kg CO2e per kWh (LHV) of the methane flared; booked in kWh so the waste gas is no PMI input
_dem = f"{HEAT_KWH / PROD_YEAR:.1f} kWh of finishing-suite air heating and {SIP_KWH_BATCH * BATCHES / PROD_YEAR:.1f} kWh of steam-in-place per kg of product (D-009)"
_eff = (f"core's calculated boiler duty, {Q_BOILER * HOURS / PROD_YEAR:.1f} kWh per kg of product from {CH4_FIRED * HOURS / PROD_YEAR:.2f} kg of methane fired "
        f"({YIELD:.2f} kWh/kg, {100 * EFF_CALC:.1f} % of the LHV)")
if c.STEAM == "biogas":
    GMP_SUPPLY = [
        {"id": "gmp-sip-heat-boiler", "title": "Finishing-suite air heating and steam-in-place: boiler heat the flowsheet does not use", "unit": "kWh", "per_year": round(FROM_BOILER, 1),
         "source": f"{_eff}, less its {Q_USED * HOURS / PROD_YEAR:.1f} kWh of flowsheet heat; first part of the {_dem} (D-010)", "factor": "heat-biogas"},
        {"id": "gmp-sip-heat-surplus", "title": "Finishing-suite air heating and steam-in-place: surplus biogas fired", "unit": "kWh", "per_year": round(FROM_SURPLUS, 1),
         "source": f"the surplus biogas ({CH4_SURPLUS * HOURS / PROD_YEAR:.2f} kg of methane per kg of product, flowsheet stream S69) fired at the boiler's {YIELD:.2f} kWh/kg; second part of the {_dem} (D-010)",
         "factor": "heat-surplus-biogas"},
        {"id": "gmp-sip-heat-purchased", "title": "Finishing-suite air heating and steam-in-place: purchased natural-gas steam for the shortfall", "unit": "kWh", "per_year": round(PURCHASED, 1),
         "source": "the rest of the GMP and steam-in-place heat, which the boiler's spare heat and the surplus biogas do not cover (D-010)", "factor": "heat-gas-steam"},
        {"id": "surplus-biogas-flared", "title": "Surplus biogas the site heat does not need, flared on site (kWh of its methane, LHV)", "unit": "kWh", "per_year": round(CH4_LEFT * LHV_KWH_KG, 1),
         "source": f"the surplus biogas (flowsheet stream S69) less what is fired for the finishing-suite heat: {CH4_LEFT / PROD_YEAR:.2f} kg of methane per kg of product at {LHV_KWH_KG:.3f} kWh/kg; flared, no heat credited (D-010)", "factor": "flare-surplus-biogas"},
    ]
else:
    GMP_SUPPLY = [
        {"id": "gmp-heat", "title": "Heating of the outdoor air of the finishing suite", "unit": "kWh", "per_year": round(HEAT_KWH, 1),
         "source": "ASSUMED: 1.23 kJ/(m3 K) x airflow x 86 400 K h x 50 % heat recovery (ADR 0093 method; the climate is a cold-continental placeholder)", "factor": HEATF},
        {"id": "sip-steam", "title": "Steam-in-place of the fermenter and its lines", "unit": "kWh", "per_year": round(SIP_KWH_BATCH * BATCHES, 1),
         "source": "ASSUMED 10 GJ per batch of one 120 m3 fermenter (D-009)", "factor": HEATF},
        {"id": "surplus-biogas-flared", "title": "Biogas the idle boiler does not fire, flared on site (kWh of its methane, LHV)", "unit": "kWh", "per_year": round(CH4_SURPLUS * HOURS * LHV_KWH_KG, 1),
         "source": f"all the digester's biogas but the fugitive share (flowsheet stream S69): {CH4_SURPLUS * HOURS / PROD_YEAR:.2f} kg of methane per kg of product at {LHV_KWH_KG:.3f} kWh/kg; flared, no heat credited (D-010)", "factor": "flare-surplus-biogas"},
    ]
consumables = [
    {"id": "gmp-fans", "title": "Fans of the finishing suite's air handling (grade D, 20 air changes per hour)", "unit": "kWh", "per_year": round(FAN_KWH, 1),
     "source": f"ASSUMED: {GMP_AREA_M2:.0f} m2 x {GMP_H_M:.0f} m x 20 /h = {AIR_M3S:.1f} m3/s, SFP 1500 W/(m3/s) on supply and extract, {HOURS:g} h (D-009, core ADR 0093 method by hand: its command needs a 3D layout)",
     "factor": "electricity-site"},
    *GMP_SUPPLY,
    {"id": "gmp-cool", "title": "Cooling and humidification of the finishing suite's air", "unit": "kWh", "per_year": round(COOL_KWH, 1),
     "source": "ASSUMED 30 % of the fan electricity", "factor": "electricity-site"},
    {"id": "wfi", "title": "Water for injection (vapour compression) for the finishing steps and the cleaning rinses", "unit": "kWh",
     "per_year": round(WFI_M3_BATCH * 1000 * WFI_KWH_KG * BATCHES, 1),
     "source": f"ASSUMED {WFI_M3_BATCH:g} m3 per batch x {WFI_KWH_KG} kWh/kg", "factor": "electricity-site"},
    {"id": "effluent-aeration", "title": "Aeration, recycle pumps and mixers of the effluent's activated-sludge treatment (nitrification and denitrification)", "unit": "kWh", "per_year": round(WWT_KWH, 1),
     "source": (f"{O2_KG / PROD_YEAR:.1f} kg O2 per kg of product: COD {EFF_COD / PROD_YEAR:.1f} kg x (1 - {SLUDGE_COD} to sludge) - 2.86 x {N_REMOVED / PROD_YEAR:.1f} kg N denitrified + 4.57 x the same nitrified, "
                f"at {O2_PER_KWH} kg O2/kWh, plus {PUMP_KWH_M3} kWh/m3 for {EFF_M3 / PROD_YEAR:.2f} m3 (utility-wwtp D-007's conventions; removal {100 * N_REMOVAL:.0f} % ASSUMED; flowsheet stream S67, D-010)"),
     "factor": "electricity-site"},
    {"id": "effluent-ferric-chloride", "title": "Ferric chloride for the effluent's phosphorus precipitation (anhydrous basis)", "unit": "kg", "per_year": round(FECL3_KG, 1),
     "source": f"{FE_PER_P:g} mol Fe per mol P x {100 * P_REMOVAL:.0f} % of {EFF_P / PROD_YEAR:.2f} kg P per kg of product (US EPA 2010 design ratio as utility-wwtp D-008; removal ASSUMED, D-010)",
     "factor": "ferric-chloride"},
]


def cons(e):
    out = {"id": e["id"], "title": e["title"], "unit": e["unit"], "per_year": e["per_year"], "source": e["source"], "factor": e["factor"]}
    return out


FLOWS = [
    ("feed:MOLF", "beet-molasses", "flowsheet stream S1 (D-004)"),
    ("feed:CSLF", "corn-steep-liquor", "S2"), ("feed:WATP", "water-kg", "S3 and the column buffers"),
    ("feed:BETF", "betaine", "S4"), ("feed:DMBF", "dmbi", "S5"), ("feed:COF", "cobalt-chloride-hexahydrate", "S6"),
    ("feed:DAPF", "diammonium-phosphate", "S7"), ("feed:SALF", "mineral-salts", "S8"),
    ("feed:AMHF", "ammonium-hydroxide-25", "S13, S18"), ("feed:NACNF", "sodium-cyanide", "S29"),
    ("feed:NAOHF", "naoh-32", "S30"), ("feed:CIPNF", "naoh-1", "resin cleaning"),
    ("feed:H2O2F", "h2o2-50", "S62"), ("feed:ACEF", "acetone", "make-up streams"),
    ("feed:POWER", "electricity-site", "energy streams from POWER"), ("feed:ACIDF", "sulfuric-acid", "release acid"),
    ("product:CW", "cooling-water", "heat rejected to cooling water"), ("product:CHW", "chilled-water", "crystalliser"),
]
flows = []
if c.STEAM != "biogas":
    FLOWS.append(("feed:LPS", "heat-site", "purchased steam to the acetone column, the dryer, the steriliser and the extraction heater"))
for key, fac, src in FLOWS:
    flows.append({"key": key, "factor": fac, "source": "flowsheet " + src})
flows += ([{"key": "feed:BGS", "free": True, "source": "heat of the plant's own biogas boiler for the sterilisation, the extraction, the acetone column and the dryer: internal, no burden of its own (the biogas carbon is biogenic, D-010); the finishing-suite air heating and the steam-in-place are the consumables gmp-sip-heat-*"}] if c.STEAM == "biogas" else []) + [
    {"key": "feed:AIRF", "free": True, "source": "ambient air, resource without burden (the compressor power is in feed:POWER)"},
    {"key": "feed:AIRB", "free": True, "source": "ambient combustion air of the biogas boiler"},
    {"key": "product:BGSTEAM", "free": True, "source": "heat of the biogas boiler used inside the plant (internal)"},
    {"key": "product:BGX", "free": True, "source": (f"surplus biogas, {100 * CH4_SURPLUS / CH4_DIGESTER:.0f} % of the digester methane ({CH4_SURPLUS * HOURS / PROD_YEAR:.1f} kg of methane per kg of product): {CH4_LEFT / PROD_YEAR:.2f} kg of its methane per kg flared on site "
                                                     f"(consumable surplus-biogas-flared); only where the boiler's spare heat falls short of the finishing-suite air heating and the steam-in-place is it fired for them "
                                                     f"(consumable gmp-sip-heat-surplus, {FROM_SURPLUS / PROD_YEAR:.2f} kWh per kg): both charged with their unburnt methane and their share of the fossil carbon, no credit (D-010)")
                                                    if c.STEAM == "biogas" else "biogas not fired by the idle boiler: flared on site (consumable surplus-biogas-flared, with its unburnt methane and its share of the fossil carbon), no credit (D-010)"},
    {"key": "product:VENT", "emission": True, "source": "fermenter and seed off-gas"},
    {"key": "product:STACK", "emission": True, "source": "boiler flue gas"},
    {"key": "product:FUG", "emission": True, "source": "fugitive biogas: 1.5 % of the digester methane (ASSUMED, range 1-2 %), biogenic"},
    {"key": "product:EFF", "factor": "effluent-treatment", "treatment": {"kind": "waste", "route": "activated-sludge treatment of the digester effluent (nitrification, pre-denitrification, ferric chloride for phosphorus) and discharge; the cobalt and the sulfate are not treated as designed (D-010)"},
     "source": (f"digester effluent (D-010): {EFF_COD / PROD_YEAR:.0f} kg COD, {EFF_N / PROD_YEAR:.1f} kg N, {EFF_P / PROD_YEAR:.2f} kg P and {EFF_CO / PROD_YEAR:.3f} kg Co per kg of product; the treatment's N2O and CH4 are the factor effluent-treatment, "
                f"its aeration and ferric chloride the consumables effluent-aeration and effluent-ferric-chloride; its waste sludge goes to incineration with energy recovery outside the boundary (cut-off, as utility-wwtp)")},
    {"key": "emission:CO2", "elementary": {"compartment": "air", "origin": "biogenic"}, "source": "CO2 of the culture, the boiler, the fugitive biogas and the dissolved CO2 of the effluent: biogenic carbon of the sugar and the biomass (ISO 14067, TfS v3: reported separately)"},
    {"key": "emission:CH4", "elementary": {"compartment": "air", "origin": "biogenic"}, "source": "methane of the fugitive biogas (1.5 % of the digester methane, ASSUMED, 1-2 %) and the boiler's unburnt 1 %, biogenic (D-010)"},
]
for comp, why in (("H2O", "water vapour and water"), ("O2", "oxygen of the off-gas and the flue gas"), ("N2", "nitrogen")):
    flows.append({"key": f"emission:{comp}", "free": True, "source": why})
for comp in ("ACE", "ASH", "B12", "B12S", "BET", "COCL", "CSLO", "DAP", "DMBI", "H2O2", "H2SO4", "HOCBL", "NA2SO4", "NACN", "NACNO", "NAOH", "NH3", "NH4CL", "NSM", "SUC", "X"):
    flows.append({"key": f"emission:{comp}", "free": True, "source": "declared zero: the component is not in the off-gas, flue gas or fugitive biogas (library lci/mappings.yaml pass_through); the effluent's constituents are reported in checks/balances.md, not as emission flows"})
# Carbon accounting (D-011): the acetone make-up, the cyanide and the DMBI carry fossil carbon, which
# the digester and the boiler turn into CO2; core traces it through the plant and splits the CO2 and
# CH4 emissions into a fossil and a biogenic part. Carbon contents from the streams' formulas.
BIOGENIC = {
    "MOLF": (1.0, "beet molasses: carbon fixed by the sugar beet"),
    "CSLF": (1.0, "corn steep liquor: carbon fixed by the maize"),
    "BETF": (1.0, "betaine from sugar-beet vinasse, ASSUMED (a synthetic betaine would be fossil)"),
    "DMBF": (0.0, "5,6-dimethylbenzimidazole, synthetic: fossil"),
    "NACNF": (0.0, "sodium cyanide from natural-gas HCN: fossil"),
    "ACEF": (0.0, "acetone of the cumene route: fossil; the make-up replaces the acetone lost to the effluent, which the digester and the boiler turn into CO2 (D-010)"),
    "B12P": (round(B12P_BIOGENIC, 4), "the DMBI and the cyanide carbon of the corrinoids (10 of 63 carbons of cyanocobalamin) and the residual acetone are fossil, the rest from the sugar"),
    "EFF": (1.0, "ASSUMED: the effluent's residual organics are counted as the molasses'; its fossil residue (the 10 % of the acetone the digester leaves and the DMBI, about 5.4 kg C per kg of product) is charged as fossil CO2, as the activated-sludge treatment would mineralise it (D-011)"),
}
CARBON = {}
for key in [k for k, _, _ in FLOWS if k.startswith("feed:") and k != "feed:POWER"] + ["feed:AIRF", "feed:AIRB", "product:B12P", "product:BGX", "product:EFF"]:
    node = key.split(":")[1]
    entry = {"total": round(_carbon(node), 6)}
    if node in BIOGENIC:
        entry["biogenic_fraction"] = BIOGENIC[node][0]
        entry["source"] = f"carbon from the stream compositions' formulas (flowsheet); {BIOGENIC[node][1]}"
    else:
        entry["source"] = "carbon from the stream compositions' formulas (flowsheet)" + ("" if entry["total"] else ": carbon-free")
    CARBON[key] = entry
lca = {
    "schema": "cheme/lca/v1", "kind": "lca",
    "goal": "Cradle-to-gate screening life cycle assessment of 1 kg of crystalline cyanocobalamin (vitamin B12, dried, unpackaged) by aerobic fed-batch fermentation, "
            "from molasses and the other purchased inputs to the plant gate at the concept stage: a climate-change result with every background a stated proxy, "
            "the cobalt and cyanide flows as inventory, and the sensitivity of the result to the assumptions that drive it. Not a multi-impact LCA: the packaged methods "
            "are climate change only (D-012).",
    "functional_unit": {"product": "B12P", "amount": 1, "unit": "kg", "source": "1 kg of dried crystalline cyanocobalamin as sold (96.2 wt% cyanocobalamin, 3.5 wt% water, 0.3 wt% acetone) at the plant gate, unpackaged; stream S58 (D-002, D-012)"},
    "boundary": "cradle-to-gate", "case": "design", "year": 2026, "location": "GLO",
    "technology": "Aerobic fed-batch fermentation of Ensifer adhaerens (Pseudomonas denitrificans) on beet molasses in 16 x 120 m3 fermenters, heat extraction, cyanidation, resin adsorption, alumina polish, antisolvent crystallisation and drying; solvent recovery and anaerobic effluent treatment inside the boundary; 9.8 t/a",
    "rights": "CC-BY-4.0: the ChemE-as-Code process library's own concept design (LICENSE-DATA)",
    "system_model": "cutoff",
    "allocation": {"method": "none"},
    "carbon_accounting": {"biogenic": "zero-zero", "content": CARBON},
    "flows": flows,
    "consumables": [cons(e) for e in consumables] + [
        {"id": "resin-adsorbent", "title": "Macroporous adsorbent resin consumed by AD201", "unit": "kg", "column": "AD201", "factor": "resin-polymer",
         "source": "bed loaded over the resin life (core column model), 200 cycles ASSUMED",
         "disposal": {"kind": "waste", "route": "incineration with energy recovery", "factor": "incineration-kg", "source": "as charged"}},
        {"id": "alumina-adsorbent", "title": "Chromatographic alumina consumed by PL401", "unit": "kg", "column": "PL401", "factor": "alumina-activated",
         "source": "bed loaded over the life of 100 cycles (core column model), ASSUMED",
         "disposal": {"kind": "waste", "route": "landfill of spent alumina, ASSUMED", "factor": "landfill-kg", "source": "as charged"}},
    ],
    "operation": {"hours_per_year": HOURS, "life_years": 20,
                  "source": "design basis 8400 h; 20 a service life ASSUMED"},
    "emission_exclusions": [
        {"id": "hcn-vents", "method": "equipment-leaks", "equipment": ["R201", "AD201"],
         "reason": "Hydrogen cyanide from the cyanidation tank and the resin flow-through is not estimated: the tank is closed and held at pH 10.5 (3.7 % of the free cyanide as HCN at that pH (97.5 % at pH 7.5, 0.4 % at 11.5), `cheme chemistry speciation`), vented to a caustic-peroxide scrubber that is not in the flowsheet. An open input, not a zero (D-006)."},
        {"id": "filters-hvac-cleaning", "method": "equipment-leaks", "reason": "Filters, gloves, laboratory chemicals, packaging and the cleaning-in-place chemicals other than the resin's caustic are outside the boundary (cut-off below 1 %, ASSUMED, D-012)."},
    ],
    "dataset": {"version": "0.1.0", "classification": {"isic": "2100"}, "modelling": {"principle": "attributional"},
                "geography": {"description": "Base case: a Chinese site (grid and coal steam); EU variant in the scenarios (D-012)"},
                "system_model": "cutoff", "technology_level": "current", "review": {"type": "none"},
                "data_generator": "ChemE-as-Code agent session (Claude Sonnet 5.5), unreviewed"},
}
wt(ROOT / "lca/lca.yaml", "# Goal and scope of cyanocobalamin-1 (GENERATED by scripts/b12_lca.py; DESIGN.md D-011, D-012). Schema: `cheme schema lca`.\n"
                                   + yaml.dump(lca, Dumper=D, sort_keys=False, width=220))


def fac(id_, title, unit, v, status, basis, validity, source, loc="GLO", sid="b12-concept-assumptions"):
    return {"id": id_, "source_id": sid, "title": title, "unit": unit, "values": {"climate-change": float(f"{v:.6g}")}, "status": status, "source": source,
            "year": 2026, "location": loc, "basis": basis, "validity": validity}


EU = os.environ.get('B12_REGION') == 'EU'
EL_CN, EL_EU = 0.525, 0.213        # kg CO2e/kWh: Ember Global Electricity Review 2026, China 2025 (525 gCO2e/kWh); Ember European Electricity Review 2025, EU 2024 (213 gCO2/kWh); checked on the pages 2026-12-10
HEAT_COAL = 94.6 / 1000 * 3.6 / 0.85      # IPCC 2006 Vol. 2 ch. 2 Table 2.2: 94.6 t CO2/TJ (other bituminous coal), 85 % boiler = 0.4007 kg CO2/kWh heat, combustion only
HEAT_GAS = 56.1 / 1000 * 3.6 / 0.85       # same table: 56.1 t CO2/TJ natural gas = 0.2376 kg CO2/kWh heat, combustion only
EL = EL_EU if EU else EL_CN
HEAT = HEAT_GAS if EU else HEAT_COAL
F_MOL = float(os.environ.get('B12_F_MOL', '0.30'))
F_CO = float(os.environ.get('B12_F_CO', '23.5'))   # kg CO2e per kg Co (central; Cobalt Institute 2019: CoSO4.7H2O 4.0 per kg = about 19 per kg Co, cobalt metal 28.2; Rinne et al. 2021 Int J LCA 26:2127, doi 10.1007/s11367-021-01965-3: 20.4-20.9 in total, of which 11.0-12.7 hydrometallurgy, Finnish battery-grade CoSO4)
F_ACE = float(os.environ.get('B12_F_ACE', '1.91'))  # ESIG/OSPA eco-profile of acetone (Sphera, Nov 2021)
factors = [
    fac("electricity-site", "Electricity, site grid (base case China 2025; EU 2024 by B12_REGION=EU)", "kWh", EL, "PROXY", "Ember (CC BY 4.0): China 2025 525 gCO2e/kWh (Global Electricity Review 2026, which revises the EU to 211 for 2024 and 210 for 2025), EU 2024 213 gCO2/kWh (European Electricity Review 2025), generation-based, no transmission loss", "national mean, one year; generation basis", "Ember, https://ember-energy.org/latest-insights/global-electricity-review-2026/major-countries-and-regions and https://ember-energy.org/latest-insights/european-electricity-review-2025/five-years-of-progress/ (CC BY 4.0), checked 2026-12-10", "CN"),
    fac("heat-site", "Heat from purchased steam, site (base case coal boiler, EU variant gas boiler)", "kWh", HEAT, "ESTIMATE", "IPCC 2006 Guidelines Vol. 2 ch. 2 Table 2.2 default emission factors (coal 94.6 t CO2/TJ, natural gas 56.1) at 85 % boiler efficiency (ASSUMED): COMBUSTION ONLY, mining, transport and methane leakage upstream are not included", "an industrial boiler; understates the cradle-to-gate burden", "IPCC 2006 Vol. 2 ch. 2 Table 2.2"),
    fac("heat-biogas", "Heat from the plant's own biogas boiler", "kWh", 0.0, "ASSUMED", "the CO2 of the biogas combustion is biogenic and reported separately; the digester's fugitive methane is counted as its own emission", "internal heat of the plant's own boiler", "D-010"),
    fac("heat-surplus-biogas", "Heat from the surplus biogas fired on site, per kWh", "kWh", F_SURPLUS_HEAT, "ESTIMATE", f"the boiler's unburnt methane (1 %, reaction BOIL) x 27.0 kg CO2e per kg of biogenic CH4 (IPCC AR6 GWP100) / {YIELD:.2f} kWh per kg of methane fired (core's calculated boiler duty), plus the fossil CO2 of the acetone, DMBI and cyanide carbon in the biogas ({100 * FOSSIL_GAS:.2f} % of its carbon, one well-mixed pool, D-011): {F_SURPLUS_FOSSIL:.5f} kg CO2 per kWh; the rest of the CO2 is biogenic","the plant's own biogas boiler", "D-010; IPCC AR6 WG1 ch. 7 Table 7.15"),
    fac("heat-gas-steam", "Heat from purchased natural-gas steam, per kWh", "kWh", HEAT_GAS, "ESTIMATE", "IPCC 2006 Guidelines Vol. 2 ch. 2 Table 2.2 default emission factor of natural gas 56.1 t CO2/TJ at 85 % boiler efficiency (ASSUMED): COMBUSTION ONLY, upstream supply and methane leakage not included", "an industrial gas boiler; understates the cradle-to-gate burden", "IPCC 2006 Vol. 2 ch. 2 Table 2.2"),
    fac("effluent-treatment", "Activated-sludge treatment of the digester effluent: its own N2O and CH4, per kg of effluent", "kg", F_EFFLUENT, "ESTIMATE",
        (f"N2O {N2O_KG / PROD_YEAR:.3f} kg per kg of product ({EF_N2O_PLANT:g} kg N2O-N per kg of the {EFF_N / PROD_YEAR:.1f} kg N treated and {EF_N2O_EFFLUENT:g} per kg of the {N_DISCHARGED / PROD_YEAR:.1f} kg N discharged, IPCC 2019 Refinement) x {GWP_N2O:g}, "
         f"plus CH4 {CH4_WWT_KG / PROD_YEAR:.2f} kg ({B0} kg CH4/kg COD x MCF {MCF:g} x the COD not leaving in the sludge) x 27.0 (biogenic, but counted in this background factor, so the PCF report lists it as fossil, D-011), over {EFF_M3 * 1000 / PROD_YEAR:.0f} kg of effluent per kg of product: "
         f"{WWT_DIRECT / PROD_YEAR:.1f} kg CO2e per kg of product; the method of utility-wwtp D-005; the alkalinity the nitrification and the ferric chloride consume is the digester's bicarbonate (biogenic CO2, not charged); the sludge is cut off as in utility-wwtp"),
        "this effluent's loads; the N2O factor spans 0.00016-0.045 (scripts/sensitivity.py); the cobalt (about 11 mg/L) and the sulfate are not treated as designed: the cobalt is ASSUMED to leave with the iron sludge", "D-010; IPCC 2019 Refinement Vol. 5 ch. 6; utility-wwtp DESIGN D-005"),
    fac("ferric-chloride", "Ferric chloride (anhydrous basis), per kg", "kg", F_FECL3, "ASSUMED",
        "the 0.66 kg of chlorine it carries at about 0.8 kg CO2e per kg of membrane chlor-alkali chlorine (electricity, mass allocation), plus the iron and the dissolution: an order of magnitude; range 0.3-1.5. A build with a licensed background uses the library's ferric-chloride mapping (lci/mappings.yaml) instead",
        "any ferric chloride solution, counted as FeCl3", "ASSUMED (D-010)"),
    fac("flare-surplus-biogas", "Surplus biogas flared on site, per kWh (LHV) of its methane", "kWh", F_FLARE, "ESTIMATE",
        (f"{100 * FLARE_SLIP:g} % of the methane left unburnt (US EPA AP-42 ch. 13.5: 98 % destruction for a properly operated flare, ASSUMED) x 27.0 kg CO2e per kg of biogenic CH4 (IPCC AR6 GWP100), "
         f"at {LHV_KWH_KG:.3f} kWh per kg of methane; the CH4 is biogenic but counted in this background factor, so the PCF report lists it as fossil (D-011); plus the fossil CO2 of the acetone, DMBI and cyanide carbon in the surplus biogas "
         f"({100 * FOSSIL_GAS:.2f} % of its carbon, one well-mixed pool, D-011): {F_FLARE_FOSSIL:.6f} kg CO2 per kWh of methane; no heat credited"),
        "the plant's own surplus biogas", "D-010; US EPA AP-42 ch. 13.5; IPCC AR6 WG1 ch. 7 Table 7.15"),
    fac("sulfuric-acid", "Sulfuric acid 98 wt%, per kg", "kg", 0.18, "ASSUMED", "sulfur-burning route, order of magnitude; the library's sulfuric-acid-1 is the Atlas mapping", "typical", "ASSUMED"),
    fac("water-kg", "Process water, per kg", "kg", 0.0001913, "PROXY", "desnz-ghg-2026:water-supply-gb, 0.1913 kg CO2e per m3 over 1000 kg/m3: the demineralisation is not counted", "mains water standing for demineralised water", "DESNZ 2026 (OGL v3)", "GB", "desnz-ghg-2026"),
    fac("beet-molasses", "Beet molasses (80 Brix), per kg", "kg", F_MOL, "ASSUMED", "order of magnitude of a sugar-beet co-product with an economic allocation; range 0.1-0.6 in the sensitivity", "any beet molasses; the cane molasses of China is higher in land use, lower in processing", "ASSUMED: no open dataset was found; replace with the licensed value"),
    fac("corn-steep-liquor", "Corn steep liquor (50 wt% solids), per kg", "kg", 0.50, "ASSUMED", "co-product of corn wet milling, ASSUMED (order of magnitude: Taylor et al. 2023, Front Energy Res 11:1023561, CC BY, give 0.98-1.01 kg CO2e per kg of the dried wet-milling co-products by mass allocation, about 0.5 per kg at 50 wt% solids)", "typical", "ASSUMED"),
    fac("betaine", "Betaine, per kg", "kg", 3.0, "ASSUMED", "chromatographic recovery from beet-sugar vinasse, ASSUMED", "typical", "ASSUMED"),
    fac("dmbi", "5,6-Dimethylbenzimidazole, per kg", "kg", 10.0, "ASSUMED", "multi-step fine chemical, ASSUMED (a few percent of the product's burden)", "typical", "ASSUMED"),
    fac("cobalt-chloride-hexahydrate", "Cobalt(II) chloride hexahydrate, per kg", "kg", F_CO * 0.2477, "ESTIMATE", "central 23.5 kg CO2e per kg cobalt (between the Cobalt Institute 2019 CoSO4.7H2O value of 4.0 per kg at about 21 % Co, about 19 per kg Co, and its 28.2 per kg cobalt metal; Rinne et al. 2021, doi 10.1007/s11367-021-01965-3, give 20.4-20.9 kg CO2e in total for Finnish battery-grade CoSO4, of which 11.0-12.7 hydrometallurgy) x 0.2477 kg Co per kg salt (58.93 / 237.93); the chloride route is not published", "refined cobalt chemicals; range 19-28 per kg Co in the sensitivity", "Cobalt Institute, https://www.cobaltinstitute.org/sustainability/cobalt-sulphate/ (reference year 2019), checked 2026-12-10; Rinne et al. 2021 Int J LCA 26:2127"),
    fac("diammonium-phosphate", "Diammonium phosphate, per kg", "kg", 1.6, "ASSUMED", "fertiliser-grade DAP, ASSUMED", "typical", "ASSUMED"),
    fac("mineral-salts", "Mineral salts and trace metals lump, per kg", "kg", 1.0, "ASSUMED", "mixed inorganic salts, ASSUMED", "typical", "ASSUMED"),
    fac("ammonium-hydroxide-25", "Ammonium hydroxide 25 wt%, per kg", "kg", 0.825, "ESTIMATE", "3.3 kg CO2e per kg ammonia x 0.25: IEA Ammonia Technology Roadmap 2021, global average direct 2.4 t CO2 per t (450 Mt) plus indirect 170 Mt, about 0.9 per t; upstream fuel supply not included, and China's coal-based ammonia (about 85 % of its output) is higher; the library's ammonium-hydroxide-1 reports 0.0007, a partial result with gaps, not used", "global average; understated for a Chinese supplier", "IEA (2021) Ammonia Technology Roadmap, https://www.iea.org/reports/ammonia-technology-roadmap/executive-summary"),
    fac("sodium-cyanide", "Sodium cyanide, per kg", "kg", 0.4927, "PROXY", "processes/sodium-cyanide-1 (this library), climate-change result per kg of solid sodium cyanide; KNOWN PARTIAL (nine of its flows are gaps) and probably too low (2-4 kg CO2e per kg is the usual order for cyanide from natural-gas HCN), unreviewed", "Andrussow HCN route", "processes/sodium-cyanide-1/lca/results.md"),
    fac("naoh-32", "Sodium hydroxide 32 wt%, per kg", "kg", 0.35, "ASSUMED", "1.1 kg CO2e per kg NaOH (ASSUMED, chlor-alkali on a fossil-heavy grid; Euro Chlor's 2022 eco-profile gives 0.66 per kg NaOH 100 % for European plants) x 0.32; processes/chlor-alkali-1 reports 0.0011 (partial)", "typical", "ASSUMED"),
    fac("naoh-1", "Sodium hydroxide 1 wt% solution, per kg", "kg", 0.011, "ASSUMED", "1.1 kg CO2e per kg NaOH x 0.01", "typical", "ASSUMED"),
    fac("h2o2-50", "Hydrogen peroxide 50 wt%, per kg", "kg", 0.60, "ASSUMED", "1.2 kg CO2e per kg H2O2 (ASSUMED) x 0.5", "typical", "ASSUMED"),
    fac("acetone", "Acetone, per kg", "kg", F_ACE, "PROXY", "ESIG/OSPA eco-profile of acetone (Sphera, November 2021), section 1.4.2: climate change, total 1.91 kg CO2e per kg (EF 3.0), cradle-to-gate, European producers", "European cumene route", "ESIG/OSPA (2021), https://www.esig.org/wp-content/uploads/2021/12/Eco-profile_OSPA_after-review_22.11.2021.pdf, checked 2026-12-10"),
    fac("resin-polymer", "Macroporous styrene-DVB adsorbent, per kg", "kg", 4.0, "ASSUMED", "polystyrene resin with a crosslinker and processing, ASSUMED", "typical", "ASSUMED"),
    fac("alumina-activated", "Chromatographic alumina, per kg", "kg", 0.45, "ESTIMATE", "processes/alumina-1 (this library) 0.1536 kg CO2e per kg smelter-grade alumina plus 0.3 ASSUMED for activation and sizing", "typical", "processes/alumina-1/lca/results.md plus ASSUMED"),
    fac("incineration-kg", "Incineration of a polymer waste, per kg", "kg", 2.5, "ASSUMED", "fossil carbon of the polymer burned, 0.85 kg C/kg x 3.67 less nothing credited, ASSUMED", "styrene polymer", "ASSUMED"),
    fac("landfill-kg", "Landfill of spent mineral waste, per kg", "kg", 0.02, "ASSUMED", "inert landfill, ASSUMED", "typical", "ASSUMED"),
    fac("cooling-water", "Cooling water system, per kWh of heat rejected", "kWh", 0.010 * EL, "ESTIMATE", "10 kWh electricity per MWh rejected (pumps and fans, ASSUMED) x the site grid", "recirculating tower", "ASSUMED x ember-2025:electricity-cn", "CN"),
    fac("chilled-water", "Chilled water, per kWh of cold", "kWh", 0.25 * EL, "ESTIMATE", "chiller COP 4 (ASSUMED) on the site grid", "typical", "ASSUMED x ember-2025:electricity-cn", "CN"),
]
fact = {"schema": "cheme/lca/v1", "kind": "lca_factors", "include": ["ember-2025", "desnz-ghg-2026"],
        "categories": [{"id": "climate-change", "title": "Climate change", "unit": "kg CO2-eq", "method": "GWP100", "elementary": "ipcc2021-gwp100"}],
        "sources": [{"id": "b12-concept-assumptions", "title": "Assumed and proxy factors of cyanocobalamin-1", "provider": "ChemE-as-Code process library (this entry)",
                     "version": "0.1.0", "url": "https://github.com/ChemE-as-Code/process-library", "licence": "CC-BY-4.0",
                     "attribution": "ChemE-as-Code process library, processes/cyanocobalamin-1, CC BY 4.0", "publication": "public", "redistribution": True,
                     "geography": "GLO", "year": 2026, "method": "ASSUMED engineering values and proxies, each with its basis; no licensed database content",
                     "notes": "Order-of-magnitude screening values restated in our own form; replace with sourced datasets before any decision relies on them"}],
        "factors": factors}
wt(ROOT / "lca/factors.yaml", "# Characterised factors of cyanocobalamin-1 (GENERATED by scripts/b12_lca.py). Climate change only: the packaged methods have no other category.\n"
                                       "# Every number is a PROXY, ESTIMATE or ASSUMED value with its basis: no licensed database content (DESIGN.md D-012).\n"
                                       + yaml.dump(fact, Dumper=D, sort_keys=False, width=220))
print("written", round(AIR_M3S, 1), "m3/s", round(FAN_KWH), round(HEAT_KWH), PROD_YEAR)
print(f"GMP+SIP heat {DEMAND / PROD_YEAR:.2f} kWh/kg: boiler spare {FROM_BOILER / PROD_YEAR:.2f}, surplus biogas {FROM_SURPLUS / PROD_YEAR:.2f}, purchased gas steam {PURCHASED / PROD_YEAR:.2f}; "
      f"boiler {Q_BOILER * HOURS / PROD_YEAR:.1f} kWh/kg from {CH4_FIRED * HOURS / PROD_YEAR:.2f} kg CH4 = {YIELD:.3f} kWh/kg ({100 * EFF_CALC:.1f} % LHV), flowsheet heat {Q_USED * HOURS / PROD_YEAR:.1f}; "
      f"surplus CH4 {CH4_SURPLUS * HOURS / PROD_YEAR:.3f} kg/kg ({100 * CH4_SURPLUS / CH4_DIGESTER:.1f} %), left {CH4_LEFT / PROD_YEAR:.3f} kg/kg, hypothetical coal-steam credit {CREDIT_LEFT:.2f} kg CO2e/kg; "
      f"heat-surplus-biogas {F_SURPLUS_HEAT:.5f} kg CO2e/kWh (fossil CO2 {F_SURPLUS_FOSSIL:.5f}); "
      f"fossil carbon in {_FOSSIL_IN * HOURS / PROD_YEAR:.3f} kg C/kg, in the product {_FOSSIL_PROD * HOURS / PROD_YEAR:.4f}, fossil share of the gas carbon {100 * FOSSIL_GAS:.3f} %, "
      f"product biogenic fraction {B12P_BIOGENIC:.4f}; flare {F_FLARE:.5f} kg CO2e/kWh ({F_FLARE * LHV_KWH_KG:.4f} per kg CH4)")
print(f"effluent per kg: {EFF_M3 / PROD_YEAR:.2f} m3, COD {EFF_COD / PROD_YEAR:.1f}, N {EFF_N / PROD_YEAR:.2f}, P {EFF_P / PROD_YEAR:.3f}, Co {EFF_CO / PROD_YEAR:.4f} kg; "
      f"O2 {O2_KG / PROD_YEAR:.1f} kg, aeration {WWT_KWH / PROD_YEAR:.1f} kWh, FeCl3 {FECL3_KG / PROD_YEAR:.2f} kg, N2O {N2O_KG / PROD_YEAR:.3f} kg, CH4 {CH4_WWT_KG / PROD_YEAR:.2f} kg, "
      f"direct {WWT_DIRECT / PROD_YEAR:.1f} kg CO2e (factor {F_EFFLUENT:.6f}/kg effluent)")
