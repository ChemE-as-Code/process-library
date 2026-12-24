from thermo import Chemical
n = Chemical('123-72-8'); i = Chemical('78-84-2')
print(n.name, n.Tb, i.name, i.Tb)
for T in (337.35, 340, 345, 350, 355, 360, 365, 366.25):
    pn = n.VaporPressure(T); pi = i.VaporPressure(T)
    print(f"{T:7.2f} Psat n={pn:9.1f} i={pi:9.1f} alpha={pi/pn:.4f}")
import numpy as np
Ts=np.linspace(337,366,30)
a=[i.VaporPressure(T)/n.VaporPressure(T) for T in Ts]
print("geom mean", np.exp(np.mean(np.log(a))), "min",min(a),"max",max(a))
print(n.VaporPressure.method, i.VaporPressure.method)
