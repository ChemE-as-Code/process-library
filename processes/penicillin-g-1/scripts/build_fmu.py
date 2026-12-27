"""Build the fermenter FMU, and run it to check that it reproduces the model (D-059).

    python3 scripts/build_fmu.py [--out build] [--no-run]

Needs `pythonfmu` to build and `fmpy` to run the result; neither is a dependency of this
repository, and neither is needed to use the model itself (`cheme run
process/workers/penicillin_fermenter.py`). Install them in a virtual environment of your own:

    uv venv --python 3.12 .venv-fmu
    uv pip install --python .venv-fmu/bin/python pythonfmu fmpy
    .venv-fmu/bin/python scripts/build_fmu.py

The FMU lands in `build/` and is **not committed**. A PythonFMU export carries a binary that
calls back into CPython, so it runs where that binary runs: PythonFMU 0.7.0 ships `win64` and
`linux64` only, and the FMU it builds on a Mac therefore cannot be simulated on that Mac. That
is a property of this exporter, not of the model. To run it here:

    docker run --rm --platform linux/amd64 -v "$PWD:/work" -w /work python:3.12-slim \
      sh -c 'pip install -q fmpy && python -m fmpy.cli simulate build/PenicillinFermenter.fmu'

It is a build artefact of a machine, not a portable deliverable, and a reviewer cannot read it.
What is committed is `process/workers/fermenter_fmu.py`, which is what it was built from.

The check at the end steps the FMU over the whole 230 h batch and compares its harvest with the
Python model's. They integrate the same equations, so they must agree to the integrator's own
tolerance; a difference means the FMU boundary (parameters not applied, hours read as seconds,
a master stepping past the stability limit) is wrong, which is exactly the failure an FMU hides.
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
MODEL = HERE / "process" / "workers" / "penicillin_fermenter.py"
SLAVE = HERE / "process" / "workers" / "fermenter_fmu.py"


def build(out: Path) -> Path:
    from pythonfmu import FmuBuilder

    out.mkdir(parents=True, exist_ok=True)
    FmuBuilder.build_FMU(SLAVE, dest=out, project_files=[MODEL])
    fmu = out / f"{SLAVE.stem}.fmu"
    built = out / "PenicillinFermenter.fmu"
    if fmu.exists() and fmu != built:
        shutil.move(fmu, built)
    return built if built.exists() else fmu


def run(fmu: Path, step_h: float = 1.0) -> dict[str, float]:
    """Step the FMU over the batch with FMPy and return its harvest."""
    from fmpy import simulate_fmu

    sys.path.insert(0, str(MODEL.parent))
    from penicillin_fermenter import Batch  # noqa: PLC0415

    batch = Batch()
    result = simulate_fmu(
        str(fmu),
        start_time=0.0,
        stop_time=batch.feed.t_end,
        output_interval=step_h,
        output=[
            "penicillin_kg_m3",
            "biomass_kg_m3",
            "volume_m3",
            "our_mol_m3_h",
            "oxygen_uptake_kg",
            "metabolic_heat_kw",
        ],
    )
    last = result[-1]
    return {name: float(last[name]) for name in result.dtype.names if name != "time"}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", type=Path, default=HERE / "build", help="where to write the FMU")
    parser.add_argument("--no-run", action="store_true", help="build only, do not simulate it")
    parser.add_argument("--step", type=float, default=1.0, help="communication step, h")
    args = parser.parse_args(argv)

    fmu = build(args.out)
    print(f"built {fmu.relative_to(HERE) if fmu.is_relative_to(HERE) else fmu} "
          f"({fmu.stat().st_size / 1024:.0f} kB)")
    if args.no_run:
        return 0

    try:
        from_fmu = run(fmu, args.step)
    except Exception as failure:  # noqa: BLE001 - the platform is the usual reason; say which
        if "platform" not in str(failure):
            raise
        print(f"\nnot simulated here: {failure}")
        print("PythonFMU builds win64 and linux64 binaries only; run it in a linux container")
        print("(the command is in this script's docstring) and compare its harvest with")
        print("  cheme run process/workers/penicillin_fermenter.py")
        return 0
    sys.path.insert(0, str(MODEL.parent))
    from penicillin_fermenter import Batch, simulate, summary  # noqa: PLC0415

    direct = summary(simulate(Batch()))
    print(f"\n{'':28} {'FMU':>12} {'model':>12} {'difference':>12}")
    for name, key in (
        ("titre, kg/m3", "penicillin_kg_m3"),
        ("dry cells, kg/m3", "biomass_kg_m3"),
        ("volume, m3", "volume_m3"),
        ("oxygen taken up, kg", "oxygen_uptake_kg"),
    ):
        a, b = from_fmu[key], direct[key]
        print(f"{name:<28} {a:12.5g} {b:12.5g} {abs(a - b) / max(abs(b), 1e-9):11.2%}")
    worst = max(
        abs(from_fmu[k] - direct[k]) / max(abs(direct[k]), 1e-9)
        for k in ("penicillin_kg_m3", "biomass_kg_m3", "volume_m3", "oxygen_uptake_kg")
    )
    print(f"\nlargest difference {worst:.2%}" + ("" if worst < 0.01 else "  -- above 1 %, look at it"))
    return 0 if worst < 0.01 else 1


if __name__ == "__main__":
    raise SystemExit(main())
