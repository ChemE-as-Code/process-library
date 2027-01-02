# check-script: DESIGN.md D-018
"""Binary C-301 MESH check, cheme run scripts/c301_column.py (D-018)."""
from scipy.optimize import brentq
import balance as b

# Unit molar feed. SRC-6 vapour pressures and latent heats, ideal mixing.
feed = b.run(10)["s6"]
z = feed["PCL3"] / sum(feed.values())
xd = b.X_DIST_PCL3
d = z * b.REC_PCL3 / xd
xb = (z - d * xd) / (1 - d)
light, heavy = [b.Chemical(name).VaporPressure for name in ("PCl3", "POCl3")]


def liquid(x, t):
    return b.CP_LIQ * (x*b.MW["PCL3"] + (1-x)*b.MW["POCL3"]) * (t-b.T_R201_OUT)


def bubble(x, p):
    return brentq(lambda t: x*light(t)+(1-x)*heavy(t)-p, 340, 400)


def equilibrium(y, p):
    t = brentq(lambda t: p*(y/light(t)+(1-y)/heavy(t))-1, 340, 400)
    x = p*y/light(t)
    return x, liquid(x, t), liquid(y, t) + y*latent_l + (1-y)*latent_h


top = bubble(xd, 120000)
bottom = bubble(xb, 125000)
latent_l = b.hvap("PCl3", top)
latent_h = b.hvap("POCl3", bottom)
hd = liquid(xd, top)
cond = equilibrium(xd, 120000)[2] - hd


def residual(r, stages, tray):
    # Cumulative total, component and energy balances above each cut.
    # Feed enthalpy reference zero. Stage 1 is the top equilibrium contact.
    qc = (r+1)*d*cond
    y = xd
    for i in range(1, stages+1):
        p = 120000 + 5000*(i-1)/(stages-1)
        x, h, _ = equilibrium(y, p)
        if i == stages:
            return x-xb
        f = float(i >= tray)
        net = d*xd-f*z+(f-d)*x
        heat = qc+d*hd+(f-d)*h

        def error(vap):
            return heat*(vap-x) - net*(equilibrium(vap, p+5000/(stages-1))[2]-h)

        if error(1) <= 0:
            return 1-xb
        if error(0) >= 0:
            return -xb  # trial would require negative light-key flow
        y = brentq(error, 0, 1)


if __name__ == "__main__":
    assert abs(residual(b.R_C301, 55, 10)) < 1e-9
    assert residual(3, 55, 10) > 0
    print(z, xb, top, bottom, cond, hd, liquid(xb, bottom))
    for n, tray in [(55, 10), (60, 10)]:
        r = brentq(residual, 3, 150, args=(n, tray))
        p = 120000 + 5000*(tray-1)/(n-1)
        t = bubble(z, p)
        print(n, tray, r, p, t, 1+liquid(z,t)/(z*latent_l+(1-z)*latent_h))

    # At the feed pinch both operating sections have the same x,y,T.
    for p in (120000, 125000):
        def pinch(x):
            t = bubble(x, p)
            y = x*light(t)/p
            h = liquid(x, t)
            dh = equilibrium(y, p)[2]-h
            return (x-z)*dh - h*(y-x)

        x = brentq(pinch, z, 0.02)
        t = bubble(x, p)
        y = x*light(t)/p
        h = liquid(x, t)
        print("minimum", p, ((xd-x)*(equilibrium(y,p)[2]-h)/(y-x)+h-hd)/cond-1)
