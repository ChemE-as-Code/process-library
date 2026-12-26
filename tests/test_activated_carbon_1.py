"""Independent atomic and energy checks on the concept case."""
from pathlib import Path
import runpy
import re

import pytest


def test_coal_activation():
    folder = Path(__file__).resolve().parents[1] / "processes/activated-carbon-1"
    streams, heat = runpy.run_path(str(folder / "scripts/balance.py"))["balance"]()
    # Mass contributions per formula unit, ash tracked as a conserved lump.
    weights = dict(C=12, H=1, O=16, S=32, N=14, ASH=60)

    def element(stream, atom):
        s = streams[f"S{stream}"]
        total = 0
        for species, fraction in s["composition"].items():
            parts = {k: weights[k] * int(n or 1)
                     for k, n in re.findall(r"(ASH|[CHOSN])(\d*)", species)}
            total += fraction * parts.get(atom, 0) / sum(parts.values())
        return total * s["flow"]

    for inputs, outputs in [([1], [2, 3]), ([2, 4], [5, 6]), ([3, 5, 7], [8])]:
        for atom in weights:
            assert sum(element(i, atom) for i in inputs) == pytest.approx(
                sum(element(i, atom) for i in outputs))
    assert streams["S6"]["flow"] / streams["S1"]["flow"] == pytest.approx(0.42999)
    assert heat == pytest.approx(3670.23, abs=0.01)
