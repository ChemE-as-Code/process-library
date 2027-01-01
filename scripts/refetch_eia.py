"""Stage EIA dry gas production changes for review before a joint gas-chain rebuild."""
import argparse
import csv
import io
import json
import math
import zipfile
from pathlib import Path

import open_gas
from annual_sources import fetch

OUTPUTS = (Path("gas-production-review.csv"),)
AFFECTED = (open_gas.EXTRACT, open_gas.OUTPUT)


def production(lines, year, countries):
    wanted = {"INTL." + open_gas.EIA_SERIES["gas_prod_bcm"].format(c) + ".A": c for c in countries}
    values = {}
    for line in lines:
        series = json.loads(line)
        country = wanted.get(series.get("series_id"))
        if country:
            value = dict(series["data"]).get(str(year))
            if isinstance(value, (float, int)) and math.isfinite(value) and value >= 0:
                values[country] = round(value, 3)
    if not values:
        raise ValueError(f"No EIA production for {year}")
    return values


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("year", type=int)
    args = parser.parse_args()
    factors = open_gas.load_factors(Path.cwd())
    url = factors["sources"]["eia"]["file_url"]
    old = open_gas.read_extract(Path.cwd())
    with zipfile.ZipFile(io.BytesIO(fetch(url))) as archive, archive.open("INTL.txt") as stream:
        values = production(stream, args.year, old)
    with OUTPUTS[0].open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["source", "iso3", "base_year", "base_bcm", "year", "bcm", "status"])
        for country, row in sorted(old.items()):
            before, after = row["gas_prod_bcm"], values.get(country)
            status = "OPEN" if after is None else "changed" if before != after else "same"
            writer.writerow([url, country, factors["year"], before, args.year, after, status])
    print("Review natural-gas-supply and import pool", *AFFECTED)


if __name__ == "__main__":
    main()
