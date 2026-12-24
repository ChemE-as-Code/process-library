"""Reduce the audited research archives to the portable recovery fixture."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np


def load(path):
    with np.load(path, allow_pickle=False) as data:
        return dict(data)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive_root", type=Path)
    parser.add_argument("output_npz", type=Path)
    args = parser.parse_args()
    root = args.archive_root.resolve()
    crossed = root / "a2o-adm1-post-storm-cross-replay-20261203"
    manifest = json.loads((crossed / "input-manifest.json").read_bytes())
    for name, digest in manifest["local_archives"].items():
        if sha(root / name) != digest:
            raise ValueError(f"Frozen research archive has changed: {name}")
    start = root / "a2o-adm1-post-storm-recovery-20261203"
    long = root / "a2o-adm1-post-storm-long-recovery-run-20261203"
    day = np.arange(14 * 96, 105 * 96 + 1) / 96
    data = {"day": day}
    first = load(crossed / "initial-only/adm1.npz")
    second = load(crossed / "sludge-only/adm1.npz")
    ids = first["adm_components"]
    np.testing.assert_array_equal(second["adm_components"], ids)
    data["adm_components"] = ids
    p = ids.tolist().index("S_IP")
    for case in ("dry", "storm"):
        initial = root / f"a2o-adm1-influent-to-digester-{case}-20261203/evaluation/adm1.npz"
        state = load(initial)["states"][-1]
        data[f"initial_{case}"] = state
        clips, rows = [], []
        for end in range(21, 106, 7):
            folder = start / case if end == 21 else long / "cycles" / f"day-{end:03d}" / case
            water, digester = (load(folder / name) for name in ("waterline.npz", "adm1.npz"))
            np.testing.assert_array_equal(water["day"], np.arange(673) / 96)
            np.testing.assert_array_equal(digester["day"], water["day"])
            np.testing.assert_array_equal(digester["states"][0], state)
            take = slice(None) if end == 21 else slice(1, None)
            state = digester["states"][-1]
            rows.append(water["was"][take])
            clips.append(digester["states"][take, p] * 1000)
        data[f"was_{case}"] = np.concatenate(rows)
        data[f"dip_{case}"] = np.concatenate(clips)
    for name, replay, state in (("initial_only", first, "storm"), ("sludge_only", second, "dry")):
        np.testing.assert_array_equal(replay["day"], day)
        np.testing.assert_array_equal(replay["states"][0], data[f"initial_{state}"])
        data[f"dip_{name}"] = replay["states"][:, p] * 1000
    data["asm_components"] = load(
        Path(__file__).resolve().parents[1] / "fixtures/a2o.npz"
    )["components"]
    with args.output_npz.open("xb") as stream:
        np.savez_compressed(stream, **data)
    print(sha(args.output_npz))


if __name__ == "__main__":
    main()
