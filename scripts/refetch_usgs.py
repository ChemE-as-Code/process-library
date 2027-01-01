"""Flag US sulfur route weights for manual recalculation with the new MCS chapter."""
import argparse
from pathlib import Path

from annual_sources import fetch, review

OUTPUTS = (Path("usgs-sulfur-review.json"),)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("year", type=int, help="observation year, preceding the MCS edition")
    year = parser.parse_args().year
    edition = year + 1
    url = f"https://pubs.usgs.gov/periodicals/mcs{edition}/mcs{edition}-sulfur.pdf"
    data = fetch(url)
    if not data.startswith(b"%PDF-") or b"%%EOF" not in data[-1024:]:
        raise ValueError("Missing or incomplete USGS chapter")
    review(OUTPUTS[0], year, url, data, "markets/sulfuric-acid.yaml",
           {"US": "OPEN: verify edition and recalculate smelter and complementary shares"})


if __name__ == "__main__":
    main()
