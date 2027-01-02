"""Audit the #3168 worksheet against its pre-batch Git snapshot."""

import io
import subprocess
import tarfile
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
REV = "8f6b1efc1a920ce99f35e17658a2ece0b826b4b2"
# Registry names that differ from the supplied reference product.
ALIASES = {
    "silicon dioxide, quartz or sand": "silicon-dioxide",
    "diammonium phosphate": "diammonium-hydrogen-phosphate",
    "gypsum, natural": "gypsum",
    "1,1,1,2-tetrafluoroethane": "1-1-1-2-tetrafluoroethane",
    "cobalt chloride hexahydrate": "cobalt-chloride",
}
EXCLUSIONS = {
    "Atlas gas grade": """
        oxygen/gox-30barg-99.5 nitrogen/gan-8barg-10ppm nitrogen/lin synthesis-gas/h2-co-1-1
    """,
    "waste or scrap": """
        polyurethane-foam-scrap cattle-slurry biowaste grease-trap-waste catering-waste
        polyamide-6-waste mixed-polyolefin-waste municipal-solid-waste pet-bottle-bales
    """,
    "raw or agricultural feed": """
        air sugarcane ilmenite-concentrate corn-grain castor-oil trona beet-molasses
        sylvinite titanium-feedstock raw-natural-gas corn-stover
    """,
    "blend or formulation": """
        c4-raffinate-2 heptane-toluene-desorbent cell-culture-medium fatty-alcohols-c12-c14
        titanium-alkoxide-catalyst-solution lubricant-additives pet-wash-additives
    """,
}


def snapshot():
    archive = subprocess.check_output(
        ["git", "archive", REV, "processes/*/process.yaml", "lci/open/*.yaml"], cwd=ROOT
    )
    counts = Counter()
    excluded = {
        slug: reason for reason, names in EXCLUSIONS.items() for slug in names.split()
    }
    with tarfile.open(fileobj=io.BytesIO(archive)) as files:
        for entry in files:
            if not entry.isfile():
                continue
            data = yaml.load(
                files.extractfile(entry),
                Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader),
            )
            if entry.name.startswith("processes/"):
                chemistry = data.get("chemistry", {})
                counts.update({i["chemical"] for i in chemistry.get("inputs", [])})
                for item in chemistry.get("outputs", []):
                    if item["role"] in ("main-product", "co-product"):
                        excluded[item["chemical"]] = entry.name
            elif entry.name == "lci/open/coverage/candidates.yaml":
                excluded.update(
                    {i["id"]: "climate candidate" for i in data["candidates"]}
                )
            else:
                for activity in data.get("activities", []):
                    product = activity["reference_product"].lower()
                    reason = "open: " + activity["id"]
                    excluded[activity["id"]] = reason
                    excluded[ALIASES.get(product, product.replace(" ", "-"))] = reason
    return counts, excluded


def main():
    counts, excluded = snapshot()
    rows = yaml.safe_load((ROOT / "lci/open/coverage/long-tail.yaml").read_text())[
        "ranked"
    ]
    expected = []
    for slug in sorted(counts, key=lambda s: (-counts[s], s)):
        print(counts[slug], slug, excluded.get(slug, "ranked"))
        if slug not in excluded:
            expected.append([slug, counts[slug]])
    expected.extend([row[0], 0] for row in rows if row[0] not in counts)
    if [row[:2] for row in rows] != expected:
        raise SystemExit(
            "Worksheet differs from snapshot. Expected ranking: " + str(expected)
        )


if __name__ == "__main__":
    main()
