"""Generate Tier-0 chemical inventories from the long-tail reaction worksheet (#3168)."""

import argparse
import re
from collections import Counter
from pathlib import Path

import yaml

import open_categories

ROOT = Path(__file__).resolve().parents[1]
OPEN = ROOT / "lci/open"
# Rounded working masses from CIAAW (citation in each activity).
WEIGHTS = dict(
    H=1.008,
    C=12.011,
    N=14.007,
    O=15.999,
    F=18.998,
    Na=22.990,
    Mg=24.305,
    Al=26.982,
    K=39.098,
    Ca=40.078,
    Co=58.933,
    Ni=58.693,
)
FEEDS = dict(
    C2H4O2="acetic-acid-glacial",
    KOH="potassium-hydroxide",
    HNO3="nitric-acid",
    MgO="magnesium-oxide",
    NaOH="sodium-hydroxide",
    HF="hydrogen-fluoride",
    NH3="ammonia",
    CH4O="methanol",
    C3H6O3="lactic-acid-atlas",
    C7H6O2="benzoic-acid",
    Ni="nickel",
    AlH3O3="aluminium-hydroxide",
    CaH2O2="calcium-hydroxide",
    C4H10O="n-butanol",
    C6H10O4="adipic-acid-atlas",
    CoO="cobalt-oxide",
)
# Solution mass basis. Other mapped feeds approximated as pure.
FRACTION = {
    "HNO3": (0.60, "nitric-acid-1 product:ACID"),
    "C3H6O3": (0.881030121, "lactic-acid-1 product:LAP"),
}


def atoms(formula):
    return Counter(
        {element: int(count or 1) for element, count in re.findall(r"([A-Z][a-z]?)(\d*)", formula)}
    )


def mass(formula):
    return sum(WEIGHTS[e] * n for e, n in atoms(formula).items())


def activity(row, literature):
    slug, _, group, product, first, a, second, b = row
    inputs = []
    excess = Counter()
    reaction = f"{a} {first}" + (f" + {b} {second}" if b else "") + f" -> {product}"
    for feed, coefficient in [(first, a), (second, b)]:
        if not coefficient:
            continue
        excess.update({e: coefficient * n for e, n in atoms(feed).items()})
        if feed == "O2":
            continue  # ambient air
        fraction, basis = FRACTION.get(feed, (1, "ASSUMED neat equivalent"))
        if feed == "C2H6O":
            link = dict(
                dataset=dict(path="processes/ethanol-1/lca/dataset.yaml", product="product:ETOH"),
                content=dict(component="ETOH", fraction=0.997832833),
            )
            basis = "ethanol-1 ETOH content basis"
        else:
            link = dict(use=FEEDS[feed])
        amount = coefficient * mass(feed) / mass(product) / fraction
        inputs.append(
            dict(
                **link,
                amount=round(amount, 7),
                source=f"{feed}, {basis}. kg/kg = {coefficient} x {mass(feed):g} / {mass(product):g} / {fraction}.",
            )
        )
    excess.subtract(atoms(product))
    water = excess["O"]
    if water < 0 or excess != Counter(H=2 * water, O=water):
        raise ValueError(reaction)
    if water:
        reaction += f" + {water} H2O"
    if group == "catalyst" and not second:
        operation = "dehydration and activation of aluminium hydroxide for a porous catalyst carrier"
    elif second == "O2":
        operation = "oxidation of nickel in air"
    elif group == "solvent":
        operation = "esterification and distillation"
    else:
        operation = "neutralisation and salt recovery on an anhydrous equivalent basis"
    # Electricity for high temperature operations, steam otherwise.
    if not second or second == "O2":
        inputs.append(
            dict(
                use="electricity",
                amount=1.0,
                source="ASSUMED electric kiln, 1 kW per kg/h throughput including fans. No plant duty available.",
            )
        )
    else:
        inputs.extend(
            [
                dict(
                    use="electricity",
                    amount=0.1,
                    source="ASSUMED mixing and pumping, 1 kW per 10 kg/h. No plant load available.",
                ),
                dict(
                    use="steam-heat",
                    amount=1.25,
                    source="ASSUMED separation duty equivalent to evaporating 2 kg water/kg at about 2.25 MJ/kg (steam tables at 100 C), divided by 3.6 MJ/kWh. No plant duty available.",
                ),
            ]
        )
    title, url = literature[group]
    name = slug.replace("-", " ")
    return dict(
        id=slug,
        name=f"{name}, {operation} (open Tier-0 estimate)",
        reference_product=name,
        unit="kilogram",
        location="GLO",
        inputs=inputs,
        source=f"ASSUMED ideal route, {reaction}. Quantitative recovery with recycle. Air and water by-product unpriced. No direct losses, catalyst make-up, waste treatment, transport or infrastructure.",
        data_quality=dict(
            status="screening",
            reference_year=2026,
            geography="Global generic plant",
            sources=[
                dict(
                    citation="CIAAW, Abridged Standard Atomic Weights, for molecular mass arithmetic",
                    licence="cited-facts",
                    terms="Individual atomic masses rounded for own calculations. No table reproduced.",
                    url="https://www.ciaaw.org/abridged-atomic-weights.htm",
                ),
                dict(
                    citation=f"Family selection only, {title}",
                    licence="cited-facts",
                    terms="Context only. No inventory figures or text taken.",
                    url=url,
                ),
            ],
            notes=f"ASSUMED {operation}. Stoichiometric lower bound on feeds. Utilities are illustrative, not plant measurements.",
        ),
    )


def build():
    data = yaml.safe_load((OPEN / "coverage/long-tail.yaml").read_text())
    factors = open_categories.load_factors(ROOT)
    activities = [
        open_categories.apply(activity(row, data["literature"]), factors)
        for row in data["ranked"]
        if len(row) > 3
    ]
    return "# GENERATED by scripts/open_long_tail.py from coverage/long-tail.yaml\n" + yaml.safe_dump(
        {"schema": "cheme-as-code/lci-open-background/v1", "activities": activities},
        sort_keys=False,
        width=130,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    path = OPEN / "chemicals-long-tail.yaml"
    if parser.parse_args().check:
        if path.read_text() != build():
            raise SystemExit("Run python3 scripts/open_long_tail.py")
    else:
        path.write_text(build())
