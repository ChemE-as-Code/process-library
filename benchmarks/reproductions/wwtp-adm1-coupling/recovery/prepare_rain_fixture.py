"""Package the author-generated rain checkpoints, inlet blocks, and ADM1 traces."""

import argparse
import json
from pathlib import Path

import numpy as np

from prepare_fixture import load, sha
from run import DAYS, HERE, SAMPLES_PER_DAY, WEEK, verified_data
from run_rain_storm import RAIN_CASES

ARCHIVE_CASES = {"initial_rain_only": "initial-only", "rain_sludge_only": "sludge-only", "rain": "rain"}
WEEK_ENDS = range(21, 106, 7)
BLOCK_DAYS = np.arange(WEEK + 1) / SAMPLES_PER_DAY


def read(path):
    return json.loads(path.read_bytes())


def require_hash(path, expected):
    if sha(path) != expected:
        raise ValueError(f"Research archive hash differs: {path}")


def package(root, spec):
    cross = root / spec["research_archives"]["cross_folder"]
    protocol = cross / "protocol.json"
    require_hash(protocol, spec["research_archives"]["protocol_sha256"])
    storm = verified_data()
    ids = storm["adm_components"]
    states, initial_hashes = {}, {}
    for weather in ("dry", "rain"):
        path = root / f"a2o-adm1-influent-to-digester-{weather}-20261203/evaluation/adm1.npz"
        archive = load(path)
        np.testing.assert_equal(archive["day"][-1], DAYS[0])
        states[weather] = archive["states"][-1]
        initial_hashes[weather] = sha(path)
    np.testing.assert_array_equal(states["dry"], storm["initial_dry"])
    np.testing.assert_equal(initial_hashes["rain"], spec["research_archives"]["rain_day14_adm1_sha256"])

    packaged = {"day": DAYS, "asm_components": storm["asm_components"], "adm_components": ids,
                "initial_rain": states["rain"]}
    index = ids.tolist().index("S_IP")
    last = {case: states[initial] for case, (initial, _) in RAIN_CASES.items()}
    traces = {case: [] for case in RAIN_CASES}
    raw_blocks = []
    for block, end in enumerate(WEEK_ENDS):
        week = f"day-{end:03d}"
        water_folder = cross / "waterline" / week
        rain_was = water_folder / "waterline.npz"
        rain_hash = read(water_folder / "complete.json")["waterline_sha256"]
        require_hash(rain_was, rain_hash)
        dry_root = (root / "a2o-adm1-post-storm-recovery-20261203" if end == 21 else
                    root / "a2o-adm1-post-storm-long-recovery-run-20261203/cycles" / week)
        dry_was = dry_root / "dry/waterline.npz"
        dry_block = load(dry_was)
        np.testing.assert_array_equal(dry_block["day"], BLOCK_DAYS)
        start = block * WEEK
        np.testing.assert_array_equal(dry_block["was"], storm["was_dry"][start:start + WEEK + 1])
        was_hashes = {"rain": rain_hash, "dry": sha(dry_was)}
        rain_block = load(rain_was)
        np.testing.assert_array_equal(rain_block["day"], BLOCK_DAYS)
        raw_blocks.append(rain_block["was"])
        take = slice(None) if end == 21 else slice(1, None)
        for case, (initial, feed) in RAIN_CASES.items():
            folder = cross / ARCHIVE_CASES[case] / week
            manifest = read(folder / "complete.json")
            for key, expected in (
                ("end_day", end), ("case", ARCHIVE_CASES[case]), ("initial_weather", initial),
                ("feed_weather", feed), ("protocol_sha256", spec["research_archives"]["protocol_sha256"]),
                ("initial_file_sha256", initial_hashes[initial]), ("was_sha256", was_hashes[feed]),
            ):
                if manifest[key] != expected:
                    raise ValueError(f"{folder}: {key} differs from archive inputs")
            path = folder / "adm1.npz"
            require_hash(path, manifest["adm1_sha256"])
            adm = load(path)
            np.testing.assert_array_equal(adm["day"], BLOCK_DAYS)
            np.testing.assert_array_equal(adm["adm_components"], ids)
            np.testing.assert_array_equal(adm["states"][0], last[case])
            traces[case].append(adm["states"][take, index] * 1000)
            last[case] = adm["states"][-1]
    packaged["was_rain_blocks"] = np.stack(raw_blocks)
    for case, clips in traces.items():
        packaged[f"dip_{case}"] = np.concatenate(clips)
    return packaged


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive_root", type=Path)
    parser.add_argument("output_npz", type=Path)
    args = parser.parse_args()
    spec = read(HERE / "rain-source.json")
    data = package(args.archive_root.resolve(), spec)
    with args.output_npz.open("xb") as stream:
        np.savez_compressed(stream, **data)
    print(sha(args.output_npz))


if __name__ == "__main__":
    main()
