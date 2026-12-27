"""Relative volatilities of the C-201 pairs from published vapour-pressure fits.

n-butanal: Antoine fit NIST lists (Seprakova et al. 1959, 304 to 347 K), extrapolated above.
n-butanol: Biddiscombe et al. 1963 (362 to 399 K), isobutanol: Biddiscombe et al. 1963 (353 to 389 K).
log10(P/bar) = A - B/(T/K + C). The ratio of the pure vapour pressures is the ideal-liquid alpha.
"""
from thermo import Chemical

fits = {
    "NBAL": (3.59112, 952.851, -82.569),
    "NBOL": (4.50393, 1313.878, -98.789),
    "IBOL": (4.43126, 1236.991, -101.528),
}
p = lambda k, T: 10 ** (fits[k][0] - fits[k][1] / (T + fits[k][2])) * 1e5
th = {k: Chemical(c) for k, c in (("NBAL", "123-72-8"), ("NBOL", "71-36-3"), ("IBOL", "78-83-1"))}
print("T/K   a(NBAL/IBOL) Antoine, thermo | a(NBAL/NBOL) Antoine, thermo | a(IBOL/NBOL) Antoine, thermo")
for T in (350, 360, 370, 380, 390, 396):
    r = lambda a, b: (p(a, T) / p(b, T), th[a].VaporPressure(T) / th[b].VaporPressure(T))
    x, y, z = r("NBAL", "IBOL"), r("NBAL", "NBOL"), r("IBOL", "NBOL")
    print(f"{T}  {x[0]:.2f} {x[1]:.2f} | {y[0]:.2f} {y[1]:.2f} | {z[0]:.3f} {z[1]:.3f}")
