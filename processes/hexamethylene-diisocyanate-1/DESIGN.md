# HDI design record for issue #1488

## Boundary and evidence

The coverage register and related issue descriptions distinguish upstream HMDA
(#577) and phosgene supply from the aromatic MDI (#465) and TDI (#1161) routes.
The latter share acid gas recovery and finishing operations. HDI uses a volatile
diamine and has a public gas-phase example. IPDI from #1440 and its isophorone
chain (#1415), hydrogenated MDI with upstream diamine isomer control, and
downstream biurets and isocyanurates require separate balances. Slurry
phosgenation adds salt handling. The urea alternative introduces dicarbamate
cleavage, alcohol recycle and ammonia export (#885). None is included.

[US 2005/0070734 A1, Example 1](https://patents.google.com/patent/US20050070734A1/en)
was read online on 2026-12-26. The example gives four mol phosgene and one mol
chlorobenzene carrier per mol HMDA, inlet preheat to 593.15 K, reactor and
wash pressure 35 kPa absolute and 98.5% isolated yield. Example 1 washes HDI out
with chlorobenzene at 165 °C (438.15 K), above the decomposition temperature
of the associated carbamoyl chloride. The constraint is carbamoyl chloride
formation by recombination of HDI and HCl. S15 uses this wash temperature.
S5 and S6 are ASSUMED isothermal at 438.15 K. The reactor outlet at
inlet temperature is ASSUMED. No residence time, temperature limit for
chlorinated side products or scale-up performance is inferred.

[Ullmann's Isocyanates, Organic](https://doi.org/10.1002/14356007.a14_611.pub2),
pub2, 23 pp., §4 pp. 10–12, §§4.2.1–4.2.3 pp. 13–14, §4.3 pp. 14–16,
§5 pp. 16–17 and §§8–9 pp. 18–19, is an issue-reported reading only.
No chapter access or numerical extraction here. Only original scope notes,
calculations and cited public facts are used. Publication under CC BY 4.0
does not extend to the references.

## Material model

ASSUMED continuous production of 8000 t/a in 8000 h at a generic site.
S1 approximates the supplier's molten grade as pure HMDA. S2 and S3 are
liquid phosgene and chlorobenzene. S12 is pure-equivalent liquid HDI at
303 K and 110 kPa absolute. Colour, hydrolysable chlorine and actual assay
limits remain open. S8 is dry HCl gas for a local consumer. All stream states
apart from the cited conditions are ASSUMED boundary values.

R101 includes evaporation and an uncatalysed gas reaction. One HMDA consumes
two phosgenes and produces one HDI and four HCl. Formula masses use IUPAC
2021 abridged weights. Per kg HDI the ideal HMDA, phosgene and HCl ratios are
0.691, 1.176 and 0.867. ASSUMED complete conversion and selectivity put the
entire yield deficit into unrecovered HDI equivalent in C202 bottoms.
Divide the ideal ratios by 0.985 and add the S9 purge to fresh phosgene.
Actual oligomers and side chemistry require residue analyses and kinetics.

T101 uses an ASSUMED 2 kg additional circulating wash per kg crude HDI.
S15 is ASSUMED pressurised to 350 kPa before flashing into T101.
At 438.15 K take chlorobenzene vapour pressure as roughly 230 kPa
(ASSUMED). With all HDI liquid and all HCl and phosgene gaseous, solve
35 y = 230 x for chlorobenzene mole fractions in gas and liquid by
bisecting the vaporised molar flow. Of 2709.84 kg/h, S5 carries 2666.34
kg/h to V101 and S6 carries 43.50 kg/h with HDI to C201 (1058.73 kg/h total).
V101 returns all vapour-phase solvent as condensate S16 to M201 (ASSUMED).
V101 groups gas compression, condensation and polishing, returning 99.5%
of excess phosgene. S9 represents the combined dry purge as phosgene
equivalent. C201 returns 40.79 kg/h via S10. Combined S10 and S16
recover 99.9% of total chlorobenzene. The rest
leaves with 15.23 kg/h HDI equivalent in S13 for hazardous incineration.
C202 represents vacuum finishing including product cooling and transfer.
These ideal splits need measured acid gas solubilities and HDI/solvent VLE.
Screen NRTL with fitted liquid parameters and a real gas model for the
compressed gas. No fitted interactions, phase checks or LLE data are claimed.

The PFD tolerance is 0.00001 kg/h absolute plus 1e-8 relative.
The script separately checks mass and C, H, N, O and Cl in kmol atoms/h
across each step and the gate to 1e-8 before rounding.

## Independent duty check and limitations

No DWSIM executable was available on PATH or under /opt or /usr. R101,
T101, V101, M201 and both columns remain unsimulated. The following hand
check uses rounded flows and ASSUMED lumped enthalpy increments, with
electric heating at unit efficiency. It bounds no equipment rating.

- Evaporation and preheat of HMDA, total phosgene and carrier require
  (701 × 800 + 2388 × 450 + 679 × 650) / 3600 ≈ 577 kW using kJ/kg.
- At an ASSUMED reflux ratio of 0.5 for each column, C201 needs
  40.79 × 1.5 × 320 / 3600 ≈ 5.44 kW and C202 needs
  1000 × 1.5 × 300 / 3600 = 125 kW. Feed sensible corrections are omitted.
- Scale the 100 kW compression and drives allowance by wet to dry gas
  molar flow, 59.92 / 36.22, giving about 165 kW before condensation.
  Q6 heats S15 from the nominal 310 K pool at 1.5 kJ/(kg K), requiring
  2030.46 × 128.15 × 1.5 / 3600 ≈ 108 kW.
- Total electricity is 981.32 kWh/t. Assuming 150 MJ/kmol reaction heat
  release and negligible net sensible export gives 981.32 + 6.04 × 150 / 3.6
  ≈ 1233 kW rejected. Q5 aggregates site cooling at T101. This includes
  V101 solvent condensation (roughly 2666 × 320 / 3600 ≈ 237 kW), which
  offsets internal vaporisation and is counted only once. Check local
  flash heat supply, HDI volatility and refrigeration with rigorous VLE.

## Safety and next review

[CDC phosgene fact sheet](https://www.cdc.gov/chemical-emergencies/chemical-fact-sheets/phosgene.html)
reviewed 2026-12-26 for delayed lung injury risk. Adjacent supply avoids a
modelled storage tank. Liquid holdup, recycle inventory and isolation time
remain unknown. S9 goes to external phosgene destruction and acid neutralisation.
Vacuum exhaust, startup, relief and leak loads require separate quantification
and containment review. No destruction credit or zero stack release is assumed.
Verify monitoring, emergency isolation, wet HCl corrosion and materials
compatibility before equipment selection. Next obtain paired vent and residue
assays, recovery data and metered duties to revise the inventory. No safety
approval, detailed engineering or 3D release follows from this concept.
