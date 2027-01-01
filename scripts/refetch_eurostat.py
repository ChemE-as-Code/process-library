"""Review Eurostat gas import origins for one existing consumer per invocation."""
import argparse
import json
from pathlib import Path

import open_gas
from annual_sources import fetch, review

OUTPUTS = (Path("eurostat-import-review.json"),)


def imports(table, geo, year, old):
    values = {}
    for index, value in table["value"].items():
        offset = int(index)
        labels = {}
        for dimension, size in reversed(list(zip(table["id"], table["size"], strict=True))):
            offset, position = divmod(offset, size)
            codes = table["dimension"][dimension]["category"]["index"]
            labels[dimension] = next(code for code, i in codes.items() if i == position)
        if labels["geo"] != geo or labels["time"] != str(year) or labels["unit"] != "TJ_GCV":
            raise ValueError("Unexpected Eurostat geography, year or unit")
        if labels["siec"] == "G3000":
            partner = labels["partner"]
            values[partner] = dict(tj_gcv=value, changed=round(value) != old.get(partner, 0))
    if "TOTAL" not in values:
        raise ValueError("Missing gas import total")
    missing = old.keys() - values.keys()
    if missing:
        raise ValueError(f"Missing Eurostat partners: {', '.join(sorted(missing))}")
    return values


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("year", type=int)
    old = open_gas.read_eurostat(Path.cwd())
    parser.add_argument("geo", choices=sorted(old))
    args = parser.parse_args()
    query = open_gas.load_factors(Path.cwd())["sources"]["eurostat"]["query"]
    url = query.replace("2024", str(args.year)).replace("<code>", args.geo)
    data = fetch(url)
    values = imports(json.loads(data), args.geo, args.year, old[args.geo])
    review(OUTPUTS[0], args.year, url, data, f"natural-gas-supply/{args.geo}", values)


if __name__ == "__main__":
    main()
