# The let-down of C-102's feed (D-014): S23 (373.4 K, liquid) flashed isenthalpically to 200 kPa(a)
# on an ideal liquid and gas with thermo 0.6.1's vapour pressures, liquid heat capacities and heat of
# vaporization; the pressure's effect on the liquid's enthalpy is left out.
# Run: uv run --with thermo==0.6.1 --with chemicals==1.5.2 python feed_flash.py
from thermo import Chemical

T_IN, P = 373.4, 200e3
X = {"123-72-8": 0.944074, "78-84-2": 0.0507478, "109-21-7": 0.00517773}  # S17: n-butanal, isobutanal, butyl butyrate
C = {c: Chemical(c) for c in X}


def root(f, a, b):
    """Bisection on [a, b], f changing sign once."""
    fa = f(a)
    for _ in range(60):
        m = (a + b) / 2
        if fa * f(m) <= 0:
            b = m
        else:
            a = m
    return (a + b) / 2


def k_values(t):
    return {c: C[c].VaporPressure(t) / P for c in X}


def vapour_fraction(t):
    k = k_values(t)
    return root(lambda v: sum(x * (k[c] - 1) / (1 + v * (k[c] - 1)) for c, x in X.items()), 0.0, 1.0)


bubble = root(lambda t: sum(x * k_values(t)[c] for c, x in X.items()) - 1, 340.0, 400.0)
dew = root(lambda t: sum(x / k_values(t)[c] for c, x in X.items()) - 1, 340.0, 420.0)
cp = sum(x * C[c].HeatCapacityLiquid(bubble) for c, x in X.items())  # J/(mol K)
latent = C["123-72-8"].EnthalpyVaporization(bubble)  # J/mol, n-butanal's
t = root(lambda u: vapour_fraction(u) * latent - cp * (T_IN - u), bubble + 1e-4, dew - 1e-4)
print(f"bubble point {bubble:.2f} K, dew point {dew:.2f} K at {P / 1000:.0f} kPa(a)")
print(f"after the let-down: {t:.2f} K, vapour fraction {vapour_fraction(t):.4f} (mole)")
