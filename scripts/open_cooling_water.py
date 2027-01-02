"""Cooling water of power plants from US EIA plant data (public domain), for lci/open/sources/category-factors.yaml.

`sources/cooling-water-2024.csv` holds one row per plant and technology: net generation, water withdrawn and water
consumed in the year. `medians` gives the gal per MWh of category-factors.yaml (`water` of `technologies`); the tests
compare the two. To write the extract again from the files of the EIA (pinned by sha256):

    uv run --with openpyxl scripts/open_cooling_water.py --cooling Cooling_Boiler_Generator_Data_Summary_2024.xlsx \\
        --generation EIA923_Schedules_2_3_4_5_M_12_2024_Final.xlsx

Kept: plants whose only cooling is a recirculating system with a cooling tower (natural, induced or forced draft),
no combined heat and power, both volumes reported, net generation above zero; months without a volume or
without net generation are left out.
The cooling file gives no generation for solar thermal plants: theirs is the year's net generation of form EIA-923.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
from collections import defaultdict
from collections.abc import Iterable, Iterator
from pathlib import Path
from statistics import median

EXTRACT = Path("lci/open/sources/cooling-water-2024.csv")
SHA256 = {
    "cooling": "28183060f2e6068e7ff88544010c4fc8f1e5d0cdf64dd2a4e0c67befa4908096",
    "generation": "c7c4d3d3dc79ba136920a38563ff28bad156fe35aa9d18d4a740fdf650f8e395",
}
# the technology of the EIA -> the technologies of category-factors.yaml it stands for
TECHNOLOGIES = {
    "Conventional Steam Coal": ("coal",),
    "Natural Gas Fired Combined Cycle": ("gas",),
    "Natural Gas Steam Turbine": ("oil",),  # ASSUMED for oil: three oil plants report, with 0.1 TWh together
    "Nuclear": ("nuclear",),
    "Wood/Wood Waste Biomass": ("bioenergy",),
    "Solar Thermal without Energy Storage": ("solar-csp",),
    "Solar Thermal with Energy Storage": ("solar-csp",),
}
TOWERS = ("(RI) Recirculate", "(RF) Recirculate", "(RN) Recirculate")
COLUMNS = ("technology", "plant_code", "net_generation_mwh", "withdrawal_mgal", "consumption_mgal")


def number(value: object) -> float | None:
    return float(value) if isinstance(value, (int, float)) else None


def table(path: Path, sheet: str, first: str) -> Iterator[dict[str, object]]:
    """The rows under the header row, which is the one whose first cell reads *first*."""
    import openpyxl

    header: list[str] | None = None
    for row in openpyxl.load_workbook(path, read_only=True, data_only=True)[sheet].iter_rows(values_only=True):
        cells = [" ".join(str(c).split()) if c is not None else "" for c in row]
        if header is None:
            header = cells if cells[0] == first else None
        else:
            yield dict(zip(header, row, strict=False))
    if header is None:
        raise ValueError(f"{path}: no header row that starts with {first!r}")


def extract(cooling: Iterable[dict[str, object]], generation: Iterable[dict[str, object]]) -> list[dict[str, object]]:
    solar: dict[object, float] = defaultdict(float)
    for row in generation:
        if row["Reported Fuel Type Code"] == "SUN":
            solar[row["Plant Id"]] += number(row["Net Generation (Megawatthours)"]) or 0.0
    plants: dict[tuple[str, object], list[float]] = defaultdict(lambda: [0.0, 0.0, 0.0])
    for row in cooling:
        name = str(row["Generator Primary Technology"])
        taken, lost = number(row["Water Withdrawal Volume (Million Gallons)"]), number(row["Water Consumption Volume (Million Gallons)"])
        if (name not in TECHNOLOGIES or taken is None or lost is None or row["Combined Heat and Power Generator?"] != "N"
                or not str(row["860 Cooling Type 1"]).startswith(TOWERS) or str(row["860 Cooling Type 2"] or "").strip()):
            continue
        net = sum(number(value) or 0.0 for key, value in row.items() if key.startswith("Net Generation"))
        is_solar = "solar-csp" in TECHNOLOGIES[name]
        if net <= 0 and not is_solar:
            continue
        total = plants[name, row["Plant Code"]]
        total[0] = solar[row["Plant Code"]] if is_solar else total[0] + net
        total[1] += taken
        total[2] += lost
    return [
        dict(zip(COLUMNS, (name, code, round(net), round(taken, 3), round(lost, 3)), strict=True))
        for (name, code), (net, taken, lost) in sorted(plants.items(), key=lambda item: (item[0][0], int(str(item[0][1]))))
        if net > 0
    ]


def medians(rows: Iterable[dict[str, str]]) -> dict[str, tuple[int, int, int]]:
    """Technology of category-factors.yaml: gal per MWh withdrawn and consumed, medians of the plants, and their number."""
    found: dict[str, list[tuple[float, float]]] = defaultdict(list)
    for row in rows:
        net = float(row["net_generation_mwh"])
        for tid in TECHNOLOGIES[row["technology"]]:
            found[tid].append((float(row["withdrawal_mgal"]) * 1e6 / net, float(row["consumption_mgal"]) * 1e6 / net))
    return {tid: (round(median(w for w, _ in plants)), round(median(c for _, c in plants)), len(plants)) for tid, plants in found.items()}


def read(library: Path) -> list[dict[str, str]]:
    with (library / EXTRACT).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(line for line in handle if not line.startswith("#")))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write the committed extract of the EIA cooling water data.")
    parser.add_argument("--library", type=Path, default=Path("."))
    parser.add_argument("--cooling", type=Path, required=True, metavar="XLSX")
    parser.add_argument("--generation", type=Path, required=True, metavar="XLSX")
    args = parser.parse_args(argv)
    for key, sha in SHA256.items():
        if hashlib.sha256(getattr(args, key).read_bytes()).hexdigest() != sha:
            parser.error(f"--{key}: not the pinned file (sha256 {sha})")
    rows = extract(table(args.cooling, "Summary", "Utility ID"), table(args.generation, "Page 1 Generation and Fuel Data", "Plant Id"))
    with (args.library / EXTRACT).open("w", encoding="utf-8", newline="") as handle:
        handle.write(
            "# US EIA, Thermoelectric cooling water data 2024 and form EIA-923 2024 (net generation of solar thermal). Public domain,\n"
            "# https://www.eia.gov/about/copyrights_reuse.php. Plant totals by scripts/open_cooling_water.py, which states the selection.\n"
        )
        writer = csv.DictWriter(handle, COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    for tid, (taken, lost, plants) in medians(read(args.library)).items():
        print(f"{tid}: {taken}/{lost} gal per MWh withdrawn/consumed, {plants} plants")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
