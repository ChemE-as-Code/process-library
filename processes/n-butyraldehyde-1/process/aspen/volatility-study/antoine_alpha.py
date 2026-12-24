from thermo import Chemical
n=Chemical('123-72-8'); i=Chemical('78-84-2')
pn=lambda T:10**(3.59112-952.851/(T-82.569))*1e5
pi=lambda T:10**(3.87395-1060.141/(T-63.196))*1e5
for T in (310,320,330,336):
    print(T, "Seprakova-Antoine alpha", round(pi(T)/pn(T),4), "thermo", round(i.VaporPressure(T)/n.VaporPressure(T),4), "Pn",round(pn(T)),round(n.VaporPressure(T)))
for T in (337.25,347.18):
    print(T,"extrap alpha", round(pi(T)/pn(T),4))
