"""Compare a published 500-day run with the independent direct-QSDsan baseline."""

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read_json(path):
    return json.loads((ROOT / path).read_bytes())


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def main():
    reference = read_json("inputs/reference-streams.json")
    record = read_json("process/simulation-run.json")["cases"][reference["case"]]
    require(
        record["schema"] == "cheme/adapter-result/v2"
        and record["status"] == "completed",
        "Expected a completed v2 worker record.",
    )
    outcome = record["outcome"]
    require(
        outcome["mode"] == "dynamic"
        and outcome["steady_state"]["state"] == "not-evaluated",
        "Unexpected numerical outcome.",
    )
    require(
        outcome["integration"]
        == {
            "start": 0,
            "requested_end": 500,
            "achieved_end": 500,
            "time_unit": "day",
            "completed": True,
        },
        "Expected a completed 500-day interval.",
    )
    actual = {stream["id"]: stream for stream in record["streams"]}
    expected = reference["streams"]
    require(actual.keys() == expected.keys(), "Stream IDs differ.")
    count = 0
    for stream, expected_cells in expected.items():
        row = actual[stream]
        require(
            row["values"].keys() == expected_cells.keys(),
            f"{stream}: quantities differ.",
        )
        require(
            set(row["filled"]) == expected_cells.keys(),
            f"{stream}: published quantities differ.",
        )
        for key, expected_cell in expected_cells.items():
            value = row["values"][key]
            require(
                value["unit"] == expected_cell["unit"], f"{stream}/{key}: unit differs."
            )
            require(
                math.isclose(
                    value["value"], expected_cell["value"], rel_tol=1e-8, abs_tol=1e-9
                ),
                f"{stream}/{key}: {value['value']} differs from {expected_cell['value']}.",
            )
            count += 1
    require(
        record["verification"]["gas_flow_basis"] == reference["gas_flow_basis"],
        "Biogas reporting temperature, pressure or water basis differs.",
    )
    print(
        f"Day 500: {count} published stream values and their units match direct QSDsan."
    )


if __name__ == "__main__":
    main()
