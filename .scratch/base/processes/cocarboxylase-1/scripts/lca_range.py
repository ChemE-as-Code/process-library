"""Lower bound, best estimate and range of cocarboxylase-1's climate result, with the E-502 options (DESIGN.md D-019, D-018).

Run after scripts/lca_chain.py (and thiamine-1's scripts/lca_chain.py and lca_range.py) and scripts/evaporator_options.py:
`python scripts/lca_range.py` (plain Python). Arithmetic on:

- lca/results.csv: the library's own result (core), thiamine, HCl and methanol gaps there: the LOWER BOUND;
- lca/screening/chain-contributions.csv: the screening chain (core): the BEST ESTIMATE;
- processes/thiamine-1/lca/screening/chain-range.csv: the thiamine's low and high ends;
- lca/screening/evaporator-options.json: the E-502 options and the azeotrope check.

Writes lca/screening/chain-range.md. The chain's remaining gaps (lca/screening/chain-results.md: the ferric
phosphate sludge's disposal and the gaps of the upstream entries) are in none of these numbers and can only add.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCR = ROOT / "lca" / "screening"
TH = ROOT.parent / "thiamine-1" / "lca" / "screening" / "chain-range.csv"

GROUPS = {
    "thiamine": {"feed:THIAF"},
    "hcl-methanol": {"feed:HCLR", "feed:HCLT", "feed:MEOHF"},
    "phosphorus": {"feed:P2O5F", "feed:H3PF"},
    "ferric-chloride": {"consumable:ferric-chloride"},
    "resins": {"consumable:strong-acid-resin", "consumable:weak-base-resin", "disposal:consumable.strong-acid-resin", "disposal:consumable.weak-base-resin"},
    "extractant": {"feed:ORGF"},
    "grid": {"feed:POWER", "product:CHW", "product:CW"},
}
# group -> (low, high, why); "thiamine" takes thiamine-1's own range
RANGE = {
    "thiamine": (None, None, "thiamine-1's screening range (processes/thiamine-1/lca/screening/chain-range.md)"),
    "hcl-methanol": (0.8, 1.3, "hydrogen-chloride-1 and methanol-1 chained on open factors, concept-stage entries with gaps: x0.8 to x1.3 (ASSUMED)"),
    "phosphorus": (1.0, 2.0, "wet-process P2O5 (Alimatun et al. 2024) is a lower bound for furnace P2O5 and purified acid: x1 to x2 (ASSUMED)"),
    "ferric-chloride": (0.86, 2.15, "0.34 to 0.85 kg CO2-eq per kg FeCl3 against the 0.395 used: a producer's 0.34 per kg of 40 % solution read per kg of FeCl3 (low) or per kg of solution (high; Ferr-Tech press release, 4 Sep 2025, basis not stated)"),
    "resins": (0.5, 3.0, "an acrylic resin's PCF for polystyrene resins: x0.5 to x3 (ASSUMED)"),
    "extractant": (0.5, 2.0, "stoichiometric proxy: x0.5 to x2 (ASSUMED)"),
    "grid": (1.0, 1.58, "UK grid factor (0.184) for the German site: x1.58 is the German generation intensity of eea-ener038-2024 (0.291 kg CO2e/kWh) over it"),
    "other": (1.0, 1.0, "steam (site gas boiler), caustic soda (Euro Chlor 2022), water, wastewater: unchanged"),
}


def contributions(path: Path) -> tuple[float, dict[str, float]]:
    rows = [r for r in csv.DictReader(path.open(encoding="utf-8")) if r["scenario"] == "baseline" and r["category"] == "climate-change"]
    total = next(float(r["impact"]) for r in rows if r["key"] == "total")
    return total, {r["key"]: float(r["impact"]) for r in rows if r["key"] != "total" and r["impact"]}


def main() -> int:
    lower, _ = contributions(ROOT / "lca" / "results.csv")
    best, contrib = contributions(SCR / "chain-contributions.csv")
    th = {r["quantity"]: float(r["kg_co2e_per_kg"]) for r in csv.DictReader(TH.open(encoding="utf-8"))}
    evap = json.loads((SCR / "evaporator-options.json").read_text(encoding="utf-8"))
    groups = {g: 0.0 for g in RANGE}
    for k, v in contrib.items():
        g = next((g for g, keys in GROUPS.items() if k in keys), "other")
        groups[g] += v
    assert abs(sum(groups.values()) - best) < 1e-3 * best
    lo_f = dict((g, r[0]) for g, r in RANGE.items())
    hi_f = dict((g, r[1]) for g, r in RANGE.items())
    lo_f["thiamine"] = th["low"] / th["best"]
    hi_f["thiamine"] = th["high"] / th["best"]
    low = sum(v * lo_f[g] for g, v in groups.items())
    high = sum(v * hi_f[g] for g, v in groups.items())
    # the per-kg factors of the chain, for the sensitivities
    hcl_f = contrib["feed:HCLR"] / 2.02013 if "feed:HCLR" in contrib else 0.0
    thia_kg = 1.28988
    base_e502 = evap["options"]["single effect (base)"]["kgco2_per_kg"]
    extra = evap["extra_hcl_kg_per_kg"]
    d_azeo = extra / 0.33 * hcl_f + extra * 40.00 / 36.46 / 0.20 * 0.132
    L = [
        "# Climate result of cocarboxylase-1: lower bound, best estimate, range (scripts/lca_range.py)",
        "",
        "Not a library LCA output: arithmetic on core's results (lca/results.csv, the screening chain's lca/screening/chain-contributions.csv) "
        "and the E-502 options (lca/screening/evaporator-options.md). Climate change, kg CO2-eq per kg of cocarboxylase tetrahydrate, "
        "cradle-to-gate, design case. The gaps left (the ferric phosphate sludge's disposal, the upstream entries' own gaps; lca/screening/"
        "chain-results.md) are in none of these numbers and can only add.",
        "",
        "| quantity | kg CO2-eq per kg | how |",
        "|---|---|---|",
        f"| lower bound | {lower:.1f} | the library's result (lca/results.md): thiamine, hydrochloric acid and methanol left as gaps; the first version gave 49.7 before the ferric chloride, resins and extractant had factors |",
        f"| best screening estimate | {best:.1f} | the screening chain (core): thiamine at thiamine-1's chain ({th['best']:.1f} per kg x {thia_kg} kg), HCl and methanol at hydrogen-chloride-1 and methanol-1 |",
        f"| range | {low:.1f} to {high:.1f} | each group at its low or high factor below, together |",
        "",
        "| group | best | low x | high x | basis |",
        "|---|---|---|---|---|",
    ]
    for g, v in groups.items():
        L.append(f"| {g} | {v:.2f} | {lo_f[g]:.2f} | {hi_f[g]:.2f} | {RANGE[g][2]} |")
    L += [
        "",
        "## E-502 options (lca/screening/evaporator-options.md) applied to the results",
        "",
        "| E-502 | E-502 kg CO2-eq/kg | lower bound | best estimate |",
        "|---|---|---|---|",
    ]
    for name, o in evap["options"].items():
        d = o["kgco2_per_kg"] - base_e502
        L.append(f"| {name} | {o['kgco2_per_kg']:.1f} | {lower + d:.1f} | {best + d:.1f} |")
    L += [
        "",
        "## The azeotrope's consequence (sensitivity, not in the base)",
        "",
        f"If the batch evaporation drives the syrup to the azeotrope ({evap['azeotrope_wt_percent']:.1f} wt% HCl), E-502 removes "
        f"{100 * evap['hcl_removal_azeotrope']:.1f} % of the HCl, not {100 * evap['hcl_removal_flowsheet']:.1f} %: {extra:.2f} kg HCl per kg of product more "
        f"go to FL101's vent and the absorber ({extra / 0.33:.2f} kg more 33 % HCl make-up at {hcl_f:.3f}, {extra * 40.00 / 36.46 / 0.20:.2f} kg more 20 % NaOH at 0.132): "
        f"+{d_azeo:.2f} kg CO2-eq per kg (best {best + d_azeo:.1f}).",
    ]
    (SCR / "chain-range.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    print(f"lower {lower:.2f} best {best:.2f} range {low:.2f}-{high:.2f} azeo +{d_azeo:.2f}; " + ", ".join(f"{g} {v:.2f}" for g, v in groups.items()))
    for name, o in evap["options"].items():
        d = o["kgco2_per_kg"] - base_e502
        print(f"  {name}: lower {lower + d:.1f} best {best + d:.1f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
