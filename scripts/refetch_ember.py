"""Refetch the reviewed Ember release and rebuild grid activities (run at repository root)."""
import argparse
import tempfile
from pathlib import Path
from annual_sources import fetch

import open_electricity as grid

OUTPUTS = (grid.EXTRACT, grid.OUTPUT)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("year", type=int)
    args = parser.parse_args()
    root = Path.cwd()
    factors = grid.load_factors(root)
    if factors["generation_year"] != args.year:
        parser.error("review generation_year and location exceptions in electricity-factors.yaml first")
    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp)
        extracts = {Path(b["extract"]) for b in factors.get("balances", {}).values()}
        for path in (grid.FACTORS, grid.open_categories.FACTORS, *extracts):
            (stage / path).parent.mkdir(parents=True, exist_ok=True)
            (stage / path).write_bytes((root / path).read_bytes())
        raw = stage / "generation.csv"
        raw.write_bytes(fetch(factors["sources"]["ember"]["file_url"]))
        grid.write_extract(raw, stage)
        (stage / grid.OUTPUT).write_text(grid.build(stage), encoding="utf-8")
        for path in OUTPUTS:
            if not path.exists() or path.read_bytes() != (stage / path).read_bytes():
                print("changed", path)
                path.write_bytes((stage / path).read_bytes())


if __name__ == "__main__":
    main()
