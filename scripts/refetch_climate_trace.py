"""Review one Climate TRACE gas subsector for the existing gas origins."""
import argparse
import json
from pathlib import Path

import open_gas
from annual_sources import fetch, review

OUTPUTS = (Path("trace-production-review.json"), Path("trace-transport-review.json"))


def observations(rows, year, kind, old):
    values = {}
    prefix = {"production": "prod", "transport": "trans"}[kind]
    for row in rows:
        code = row["country"]
        if code not in old or str(row.get("year", year)) != str(year):
            raise ValueError(f"Unexpected country or year for {code}")
        values[code] = {}
        for gas in ("co2", "ch4"):
            tonnes = float(row["emissions"][gas])
            values[code][gas] = dict(tonnes=tonnes, changed=round(tonnes) != old[code][f"{prefix}_{gas}_t"])
    missing = old.keys() - values.keys()
    if missing:
        raise ValueError(f"Missing Climate TRACE countries: {', '.join(sorted(missing))}")
    return values


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("year", type=int)
    parser.add_argument("kind", choices=("production", "transport"))
    args = parser.parse_args()
    old = open_gas.read_extract(Path.cwd())
    query = open_gas.load_factors(Path.cwd())["sources"]["climate-trace"]["query"]
    url = (query.replace("2024", str(args.year)).replace("<subsector>", "oil-and-gas-" + args.kind)
           .replace("<ISO3 list>", ",".join(sorted(old))))
    data = fetch(url)
    values = observations(json.loads(data), args.year, args.kind, old)
    review(OUTPUTS[int(args.kind == "transport")], args.year, url, data, str(open_gas.OUTPUT), values)


if __name__ == "__main__":
    main()
