"""Best estimate, floor and range of thiamine-1's screening chain (DESIGN.md D-019).

Run after scripts/lca_chain.py: `python scripts/lca_range.py` (plain Python, no cheme needed). Arithmetic on
lca/screening/chain-contributions.csv (core's per-flow contributions of the chain, kg CO2-eq per kg of thiamine
chloride hydrochloride, after the economic allocation shares of D-014); writes lca/screening/chain-range.md and chain-range.csv.

- best estimate: the chain total as core computed it;
- floor: the chain total without the ten stoichiometric or published proxies of purchased chemicals no library process
  makes (methyl formate, sodium methoxide, 2-chloroaniline, HCl gas, acetamidine hydrochloride, 3-pentanone,
  1-butanol, acetylbutyrolactone, ethyl acetate, carbon disulfide): what the library entries and open factors alone
  give, a lower bound of the screening;
- range: every group scaled by the ASSUMED factors of RANGE below, low ends together and high ends together.

The gaps left in the chain (lca/screening/chain-results.md: the salt cake's landfill, the incinerator's support fuel,
the upstream entries' consumables and wastes) are not in any of these numbers: they can only add.
"""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "lca" / "screening" / "chain-contributions.csv"
OUT = ROOT / "lca" / "screening" / "chain-range.md"
SHARE = 0.957   # the thiamine's allocation share (lca/lca.yaml, D-014); all to the thiamine is the conservative case

PROXY = {"feed:MFF", "feed:NAOMEF", "feed:OCAF", "feed:HCLGF", "feed:AMDHCLF", "feed:DEKF", "feed:BUF", "feed:ABLF", "feed:EAF", "feed:CS2F"}
LIBRARY = {"feed:ACNF", "feed:NH3F", "feed:HCLAQF", "feed:NAOHF", "feed:CL2F", "feed:HOACF", "feed:H2O2F", "feed:ETOHF"}
STEAM = {"feed:MPS", "feed:HWT"}
# group -> (low, high, why)
RANGE = {
    "proxy": (0.5, 2.0, "stoichiometric Tier 0 proxies and the European butanol eco-profile: x0.5 to x2 (ASSUMED; a Tier 0 estimate leaves out "
                        "solvents, purification and most of the energy of a multi-step fine-chemical synthesis, so its error is mostly upwards)"),
    "library": (0.8, 1.3, "the library's concept-stage upstream entries, themselves with gaps: x0.8 to x1.3 (ASSUMED)"),
    "steam": (1.0, 1.69, "steam from natural gas (base) to coal: x1.69 is the ratio of the IPCC 2006 default CO2 factors of other bituminous coal "
                         "(94 600 kg/TJ) and natural gas (56 100 kg/TJ), 2006 IPCC Guidelines Vol. 2 ch. 2 Table 2.2, at the same boiler efficiency"),
    "ww-carbon": (0.5, 1.0, "the effluent's organic carbon: half to the sludge or not oxidised (low) to all oxidised to CO2 (base and high)"),
    "other": (1.0, 1.0, "electricity (Ember 2025, China), cooling water, process water, the incinerated residues' carbon and the plant's own CO2: unchanged"),
}


def main() -> int:
    rows = [r for r in csv.DictReader(SRC.open(encoding="utf-8")) if r["scenario"] == "baseline" and r["category"] == "climate-change"]
    total = next(float(r["impact"]) for r in rows if r["key"] == "total")
    groups = {g: 0.0 for g in RANGE}
    for r in rows:
        if r["key"] == "total" or not r["impact"]:
            continue
        v = float(r["impact"])
        k = r["key"]
        if k in PROXY:
            groups["proxy"] += v
        elif k in LIBRARY:
            groups["library"] += v
        elif k in STEAM:
            groups["steam"] += v
        elif k == "product:WW":
            treat = float(r["quantity"]) * 0.00017088 * SHARE
            groups["other"] += treat
            groups["ww-carbon"] += v - treat
        else:
            groups["other"] += v
    assert abs(sum(groups.values()) - total) < 1e-3 * total, (sum(groups.values()), total)
    low = sum(v * RANGE[g][0] for g, v in groups.items())
    high = sum(v * RANGE[g][1] for g, v in groups.items()) / SHARE
    floor = total - groups["proxy"]
    lines = [
        "# Range of thiamine-1's screening chain (scripts/lca_range.py)",
        "",
        "Not a library LCA output: arithmetic on lca/screening/chain-contributions.csv (scripts/lca_chain.py). Climate change, kg CO2-eq "
        "per kg of thiamine chloride hydrochloride, cradle-to-gate, economic allocation shares of D-014 (thiamine 95.7 %) unless stated. "
        "The chain's remaining gaps (lca/screening/chain-results.md) are in none of these numbers and can only add.",
        "",
        "| quantity | kg CO2-eq per kg | how |",
        "|---|---|---|",
        f"| best screening estimate | {total:.1f} | the chain total (core) |",
        f"| floor (lower bound of the screening) | {floor:.1f} | the chain without the ten proxies of chemicals no library process makes ({groups['proxy']:.2f}) |",
        f"| low end of the range | {low:.1f} | every group at its low factor |",
        f"| high end of the range | {high:.1f} | every group at its high factor, all burdens to the thiamine (share 1 instead of {SHARE}) |",
        "",
        "| group | kg CO2-eq per kg (best) | low | high | basis of the range |",
        "|---|---|---|---|---|",
    ]
    for g, v in groups.items():
        lo, hi, why = RANGE[g]
        lines.append(f"| {g} | {v:.2f} | x{lo:g} | x{hi:g} | {why} |")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    OUT.with_suffix(".csv").write_text(f"quantity,kg_co2e_per_kg\nbest,{total:.4f}\nfloor,{floor:.4f}\nlow,{low:.4f}\nhigh,{high:.4f}\n", encoding="utf-8", newline="\n")
    print(f"best {total:.2f}, floor {floor:.2f}, range {low:.2f} to {high:.2f}; groups " + ", ".join(f"{g} {v:.2f}" for g, v in groups.items()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
