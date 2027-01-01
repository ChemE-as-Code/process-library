"""Review FAOSTAT crop production in tonnes for the existing item and country pairs."""
import argparse
import csv
import io
import zipfile
from pathlib import Path

import open_crops
from annual_sources import fetch, review

OUTPUTS = (Path("faostat-production-review.json"),)


def production(rows, year, areas, old):
    result = {}
    for row in rows:
        key = (areas.get(row["Area"]), row["Item"])
        if (key in old and row["Year"] == str(year) and row["Element"] == "Production"
                and row["Unit"] == "t"):
            value = float(row["Value"])
            result["/".join(key)] = dict(tonnes=value, changed=value != old[key])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("year", type=int)
    year = parser.parse_args().year
    factors = open_crops.load_factors(Path.cwd())
    areas = {loc["faostat"]: code for code, loc in factors["locations"].items()}
    old = {(code, item): value for (source, code, item, element, y), value
           in open_crops.read_extract(open_crops.EXTRACT).items()
           if source == "faostat-qcl" and element == "Production" and y == factors["reference_year"]}
    filename = factors["sources"]["faostat-qcl"]["file"]
    url = "https://bulks-faostat.fao.org/production/" + filename.replace(".csv", ".zip")
    data = fetch(url)
    with zipfile.ZipFile(io.BytesIO(data)) as archive, archive.open(filename) as stream:
        values = production(csv.DictReader(io.TextIOWrapper(stream, encoding="utf-8-sig")), year, areas, old)
    if len(values) != len(old):
        raise ValueError("Incomplete FAOSTAT production coverage")
    review(OUTPUTS[0], year, url, data, "lci/open/crops.yaml", values)


if __name__ == "__main__":
    main()
