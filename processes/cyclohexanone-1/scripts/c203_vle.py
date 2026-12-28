# check-script: DESIGN.md D-017 (C-203 binary azeotropes)
"""Run with cheme run scripts/c203_vle.py. Predictions only, ideal vapour."""
from scipy.optimize import brentq
from thermo import Chemical
from thermo.unifac import DOUFIP2016, DOUFSG, UNIFAC


def screen(partner, dortmund, pressure):
    pair = [Chemical(name) for name in ("phenol", partner)]
    options = dict(version=1, interaction_data=DOUFIP2016, subgroups=DOUFSG) if dortmund else {}
    groups = [c.UNIFAC_Dortmund_groups if dortmund else c.UNIFAC_groups for c in pair]
    model = UNIFAC.from_subgroups(T=400, xs=[0.5, 0.5], chemgroups=groups, **options)
    pure = [c.VaporPressure.solve_property(pressure) for c in pair]

    def bubble(x):
        xs = [1 - x, x]

        def effective_pressures(t):
            gamma = model.to_T_xs(T=t, xs=xs).gammas()
            return [g * c.VaporPressure(t) for g, c in zip(gamma, pair)]

        def residual(t):
            return sum(z * p for z, p in zip(xs, effective_pressures(t))) - pressure

        t = brentq(residual, 320, 500)
        a, b = effective_pressures(t)
        return t, (b - a) / pressure  # K_partner - K_phenol

    # At an interior crossing both K values are unity. Check the boiling
    # temperature against both pure endpoints to identify maximum boiling.
    left = 1e-6
    previous = bubble(left)[1]
    for right in [i / 100 for i in range(1, 100)] + [1 - 1e-6]:
        current = bubble(right)[1]
        if current == 0 or previous * current < 0:
            x = brentq(lambda z: bubble(z)[1], left, right)
            t, error = bubble(x)
            if abs(error) > 1e-7:
                raise ValueError("Unequal K values at crossing")
            yield x, t, t > max(pure)
        left, previous = right, current


if __name__ == "__main__":
    for dortmund in (True, False):
        for partner in ("cyclohexanone", "cyclohexanol"):
            for kpa in (10, 20, 101.3):
                print("Dortmund" if dortmund else "Original", partner, kpa, "kPa")
                roots = list(screen(partner, dortmund, kpa * 1000))
                for x, t, maximum in roots:
                    print(f"  x={x:.5f}, {t:.3f} K, maximum boiling={maximum}")
                if not roots:
                    print("  no crossing found")
