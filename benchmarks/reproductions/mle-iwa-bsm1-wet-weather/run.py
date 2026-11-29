# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = [
#   "numpy==2.5.3",
#   "scipy==1.18.1",
#   "matplotlib==3.11.2",
#   "pyyaml==6.0.3",
#   "qsdsan==1.5.3",
#   "exposan==1.5.3",
#   "biosteam==2.54.0",
#   "thermosteam==0.54.2",
# ]
# ///
"""Reproduce the MLE wet-weather benchmark from checksum-pinned public inputs."""

import argparse
import json
import os
import subprocess
import sys
from hashlib import sha256
from importlib.metadata import version
from pathlib import Path

import yaml
from iwa_reference import (
    CASES,
    HERE,
    build_reference,
    digest,
    load_inputs,
    public_file,
    run_reference,
)

ENGINES = ("reference", "mixed", "bsm1-layered")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", required=True, type=Path, help="New folder outside this repository."
    )
    parser.add_argument(
        "--cache",
        type=Path,
        default=Path(os.getenv("XDG_CACHE_HOME", Path.home() / ".cache"))
        / "cheme-reproductions/mle-bsm1",
    )
    parser.add_argument("--archive", type=Path)
    parser.add_argument(
        "--input-dir",
        type=Path,
        help="Optional folder with the two pinned IWA text inputs.",
    )
    parser.add_argument(
        "--cc",
        default=os.getenv("CC", "cc"),
        help="C compiler with a GCC-compatible command line.",
    )
    parser.add_argument("--case", nargs="+", choices=CASES, default=list(CASES))
    parser.add_argument("--engine", choices=ENGINES, help=argparse.SUPPRESS)
    parser.add_argument("--reference-library", type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if len(set(args.case)) != len(args.case):
        parser.error("Specify each case only once")
    if "rain" in args.case and "dry" not in args.case:
        args.case.insert(0, "dry")
    out = args.output.resolve()
    repository = HERE.parents[2]
    if any(path.is_relative_to(repository) for path in (out, args.cache.resolve())):
        parser.error("Select output and cache folders outside the repository")
    manifest = yaml.safe_load((HERE / "source.yaml").read_text())
    frozen = HERE / "tolerances.yaml"
    protocol = json.loads(frozen.read_bytes())
    checksum = (HERE / "storm-protocol.sha256").read_text().strip()
    if digest(frozen) != checksum:
        raise ValueError("The original storm protocol checksum differs")
    args.cache.mkdir(parents=True, exist_ok=True)
    sources = manifest["sources"]
    archive = public_file(sources["archive"], args.cache, args.archive)
    texts = {
        k: public_file(
            sources[k],
            args.cache,
            args.input_dir / sources[k]["name"] if args.input_dir else None,
        )
        for k in ("dry", "rain")
    }
    init = load_inputs(archive, texts)
    if args.engine == "reference":
        library = args.reference_library or build_reference(
            archive, out / "runtime", args.cc
        )
        run_reference(library, out, init, args.case)
    elif args.engine:
        from simulate_qsd import run_qsd

        run_qsd(out, args.engine, init, args.case)
    else:
        out.mkdir(parents=True)
        library = build_reference(archive, out / "runtime", args.cc)
        model = repository / "processes" / "wwtp-mle"
        model_hashes = {
            file: sha256(
                (model / file).read_text(encoding="utf-8-sig").encode()
            ).hexdigest()
            for file in ("mle_worker.py", "mle_clarifier.py", "process/flowsheet.yaml")
        }
        versions = {
            k: version(k)
            for k in (
                "numpy",
                "scipy",
                "matplotlib",
                "pyyaml",
                "qsdsan",
                "exposan",
                "biosteam",
                "thermosteam",
            )
        }
        (out / "run-provenance.json").write_text(
            json.dumps(
                {
                    "protocol_sha256": checksum,
                    "source_sha256": {k: digest(p) for k, p in texts.items()}
                    | {"archive": digest(archive)},
                    "versions": versions,
                    "mle_reference_revision": manifest["mle_model_revision"],
                    "mle_checkout_file_sha256_normalized_lf": model_hashes,
                    "cases": args.case,
                },
                indent=2,
            )
            + "\n"
        )
        cmd = [
            sys.executable,
            str(HERE / "run.py"),
            "--output",
            str(out),
            "--archive",
            str(archive),
            "--cache",
            str(args.cache),
            "--cc",
            args.cc,
            "--reference-library",
            str(library),
            "--case",
            *args.case,
        ]
        if args.input_dir:
            cmd.extend(("--input-dir", str(args.input_dir)))
        jobs = [subprocess.Popen([*cmd, "--engine", k]) for k in ENGINES]
        codes = [job.wait() for job in jobs]
        if any(codes):
            raise RuntimeError(
                f"Engine exit codes {dict(zip(ENGINES, codes, strict=True))}"
            )
        from comparison import analyze

        analyze(out, init[1], manifest, protocol, args.case)
        if "rain" in args.case:
            from diagnosis import diagnose

            diagnose(out, init[1])
        print(f"Completed benchmark. Results: {out}", flush=True)


if __name__ == "__main__":
    main()
