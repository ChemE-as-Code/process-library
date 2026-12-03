"""Package generated WAS and initial-state fixtures from the archived local experiments.

Raw published influent is not needed to run the downstream replay. This exporter
documents precisely which local model outputs produced the portable fixtures.
"""

import argparse
import json
from hashlib import sha256
from pathlib import Path

import numpy as np


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "archive",
        type=Path,
        help="directory containing the archived MLE and A2/O dry and rain runs",
    )
    parser.add_argument(
        "output", type=Path, help="new directory for generated fixtures"
    )
    opt = parser.parse_args()
    opt.output.mkdir(parents=True, exist_ok=True)
    if list(opt.output.iterdir()):
        parser.error("output must be an empty directory")
    records = {}
    for case in ("mle", "a2o"):
        dry = opt.archive / f"{case}-adm1-dry-20261202"
        rain = opt.archive / f"{case}-adm1-rain-20261202"
        was_file = "mle-was-source.npz" if case == "mle" else "a2o-was-source.npz"
        rain_was = rain / (
            "mle-was-source.npz" if case == "mle" else "a2o-rain-was.npz"
        )
        initial = dry / (
            "coupled-states.npz" if case == "mle" else "a2o-adm1-coupled.npz"
        )
        keys = ["components", "i_N", "i_COD"]
        if case == "a2o":
            keys.extend(["i_C", "i_P"])
        with (
            np.load(dry / was_file) as a,
            np.load(rain_was) as b,
            np.load(initial) as states,
        ):
            np.testing.assert_array_equal(a["days"], b["days"])
            np.testing.assert_array_equal(a["days"], states["days"])
            np.testing.assert_array_equal(a["was"][0], b["was"][0])
            for key in keys:
                np.testing.assert_array_equal(a[key], b[key])
            event = np.flatnonzero(
                abs(a["hydraulic_flows"][:, 0] - b["hydraulic_flows"][:, 0]) > 0.01
            )
            split = 8 * 96
            np.testing.assert_allclose(
                a["was"][: split + 1], b["was"][: split + 1], rtol=0, atol=1e-8
            )
            data = {key: a[key] for key in keys}
            data.update(
                day=a["days"],
                dry=a["was"],
                rain=b["was"],
                initial_0=states["variable_states" if case == "mle" else "states"][0],
                event=a["days"][[event[0], event[-1] + 1]],
            )
            paths = [dry / was_file, rain_was, initial]
        if case == "a2o":
            buffered = dry / "a2o-adm1-coupled-buffer-25.npz"
            with np.load(buffered) as states:
                data["initial_25"] = states["states"][0]
            paths.append(buffered)
        out = opt.output / f"{case}.npz"
        np.savez_compressed(out, **data)
        records[out.name] = {
            "sha256": sha256(out.read_bytes()).hexdigest(),
            "archived_output_sha256": {
                p.parent.name + "/" + p.name: sha256(p.read_bytes()).hexdigest()
                for p in paths
            },
        }
    print(json.dumps(records, indent=2))


if __name__ == "__main__":
    main()
