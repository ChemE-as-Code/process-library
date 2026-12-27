"""The minimum-reflux screen (scripts/audit/minimum_reflux_screen.py): Underwood with
distributing components, and the feed condition q from an enthalpy balance."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

pytest.importorskip("yaml")
pytest.importorskip("chemicals")

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts" / "audit"))

import minimum_reflux_screen as screen  # noqa: E402


def test_underwood_binary_matches_the_closed_form():
    """Constant alpha, saturated liquid feed: Rmin = (xD/z - alpha (1 - xD)/(1 - z)) / (alpha - 1)."""
    alpha, z, xD = {"A": 2.5, "B": 1.0}, {"A": 0.5, "B": 0.5}, {"A": 0.95, "B": 0.05}
    rmin, _ = screen.underwood(alpha, z, xD, 1.0, "A", "B")
    assert rmin == pytest.approx((0.95 / 0.5 - 2.5 * 0.05 / 0.5) / 1.5, rel=1e-6)


def test_a_distributing_component_raises_the_minimum():
    """A component between the keys with a share of the distillate: leaving it out of both
    Underwood sums (the screen's first version) understates the minimum."""
    alpha = {"A": 4.0, "M": 2.0, "B": 1.0}
    z = {"A": 1 / 3, "M": 1 / 3, "B": 1 / 3}
    xD = {"A": 0.6, "M": 0.35, "B": 0.05}
    full, _ = screen.underwood(alpha, z, xD, 1.0, "A", "B")
    keys_only, _ = screen.underwood({"A": 4.0, "B": 1.0}, {"A": 0.5, "B": 0.5}, {"A": 0.6, "B": 0.05}, 1.0, "A", "B")
    assert full > keys_only
    assert screen.intermediates(alpha, z, "A", "B") == ["M"]


def _pentane_hexane():
    comps = {
        "C5": screen.Component("C5", "n-pentane", "C5H12", "109-66-0", 72.15),
        "C6": screen.Component("C6", "n-hexane", "C6H14", "110-54-3", 86.18),
    }
    ps = {c: screen.psat_of(comps[c].cas) for c in comps}
    return comps, ps


def test_a_subcooled_feed_has_q_above_one():
    comps, ps = _pentane_hexane()
    z, P = {"C5": 0.5, "C6": 0.5}, 101325.0
    Tb = screen.bubble_T(z, P, ps)
    q, note = screen.feed_q(z, Tb - 30.0, P, P, ps, comps)
    assert 1.05 < q < 1.3, (q, note)
    assert "below the column's bubble point" in note


def test_a_saturated_liquid_has_q_one_and_a_let_down_liquid_flashes():
    comps, ps = _pentane_hexane()
    z, P = {"C5": 0.5, "C6": 0.5}, 101325.0
    Tb = screen.bubble_T(z, P, ps)
    q, _ = screen.feed_q(z, Tb, P, P, ps, comps)
    assert q == pytest.approx(1.0, abs=1e-6)
    # a liquid held at 300 kPa(a) and 20 K above the column's bubble point flashes on its
    # let-down: q falls below 1 (an isothermal flash at the column pressure would make it a
    # superheated vapour, q < 0, which no valve does)
    q, note = screen.feed_q(z, Tb + 20.0, 300e3, P, ps, comps)
    assert 0.0 < q < 1.0, (q, note)
