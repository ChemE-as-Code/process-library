# CHDM concept decisions

All design numbers below and in the engineering files are **ASSUMED** or
calculated from those assumptions unless individually attributed. Absolute
pressures apply throughout. No Aspen or DWSIM run, independent review or
plant qualification has taken place.

## D-001 Scope and evidence

Use 10 kmol/h dry PTA as a round calculation basis at a generic site,
8,000 h/a for 20 years. This gives 11.08 kt/a of mixed-isomer molten product
at 373 K and 101 kPa. Require at least 99 wt% CHDM and target 30 mol% cis,
70 mol% trans. [EP0353990B1, p. 2](https://data.epo.org/publication-server/rest/v1.0/publication-dates/19941130/patents/EP0353990NWB1/document.pdf#page=2)
describes approximately this mass split after distillation. The isomers have
equal molar mass. The balance idealises the product as pure CHDM equivalent.
Isomerisation and polymer-grade trace limits remain open.

Coverage and the supplied #1426 issue summaries identify no duplicate.
Use terephthalic-acid-1 upstream. pet-1 relates to the feed chain, and #510
and hydrogenated bisphenol A are outside this scope. The text of #834 was
unavailable for separate verification. No DMT supplier appears in coverage.
Making DMT here allows internal reuse of methanol. Purchased DMT would remove
the acid section and leave a methanol export requiring allocation.

[WO2005085158A1, background paragraph 0001](https://patents.google.com/patent/WO2005085158A1/en)
supports ring reduction before ester reduction. Only patent excerpts reviewed,
facts only. [Ullmann, Alcohols, Polyhydric, pub2, §2.9 pp. 273–274](https://doi.org/10.1002/14356007.a01_305.pub2)
was read by the issue author, used here as a bibliographic pointer only.
[Esin, Sezer and Nasun-Saygili, ACS Omega 11 (2026) 30045–30052](https://doi.org/10.1021/acsomega.6c01699)
(CC BY 4.0, issue summary reviewed) starts with PET flakes and requires
glycolysis, glycol recovery and BHET oligomer handling. That separate route
cannot benchmark fresh PTA or hydrogen here. No third-party content reused.

## D-002 Material model

Treat all fresh feeds as pure, neglecting upstream grade traces. R-101 includes
acid esterification with liquid methanol makeup and recycle, internal alcohol
circulation and water removal. Assume complete net conversion to molten DMT
at the block outlet. This is a limiting yield with dry recycle. Equilibrium,
water stripping, monoester carryover and the actual excess alcohol rate are
unresolved. See process/reactions.yaml for all three equations.

Assume liquid-fed fixed beds with gas disengagement and pressure conditioning
inside each block. R-102 uses Ru/C at 443 K and 10 MPa with 99% ring conversion.
R-103 uses copper chromite at 493 K and 20 MPa with 98% DMCD conversion.
Each is 100% selective on converted substrate with no substrate recycle.
Overall acid-to-diol yield before finishing is 97.02 mol%. Ignore further
reaction of residual DMT and side reactions including hydrogenolysis.
Feed 5% excess hydrogen to each bed and purge the surplus. Reject residual
diesters with 1% of formed CHDM. Per kg shipped this requires 1.19936 kg PTA
and 0.10469 kg hydrogen. The 19.404 kmol/h released methanol splits into
19.30698 recycled and 0.09702 bled. Makeup of 0.69302 supplies the bleed
and the shortfall from incomplete reduction to reach 20 kmol/h.

## D-003 Heat and work

Use screening heat releases of 205 MJ/kmol ring and 65 MJ/kmol per
ester group. At 9.9 and 9.702 kmol/h extent respectively the two cooling
circuits remove 563.75 and 350.35 kW. Neglect esterification reaction heat.
K-101 models separate intercooled branches from hydrogen-1 at 2.85 MPa,
310 K with isothermal work nRT ln(Pout/Pin) divided by 70% efficiency,
121.24 kW total. Intercooler rejection, pumping and vacuum drives remain gaps.

## D-004 Finishing and utilities

Use ideal liquid bubble points (sum of mole fraction times saturation
pressure equals column pressure), neglecting pressure drop. Fit log pressure
linearly against reciprocal temperature. For CHDM use 459.5 K at 5.3 kPa
(midpoint of the 458–461 K distillation in [EP0353990B1](https://patents.google.com/patent/EP0353990B1/en))
and the [NIST normal boiling point](https://webbook.nist.gov/cgi/cbook.cgi?ID=C105088&Mask=4)
of 556.2 K (rounded to 556 K in the fit). For DMCD use
[NIST](https://webbook.nist.gov/cgi/cbook.cgi?ID=C94600&Mask=4)
405.2 K at 1.5 kPa and an ASSUMED normal boiling point estimate of
536 K. For DMT use [OECD SIDS](https://hpvchemicals.oecd.org/ui/handler.axd?id=c5868f71-8727-4b9a-9e0a-17596521e090#page=5)
100 mmHg at 481.15 K and constant vaporisation heat about 62 kJ/mol
([NIST](https://webbook.nist.gov/cgi/cbook.cgi?ID=C120616&Mask=4)).
At 483 K this gives DMCD/CHDM and DMT/CHDM pressure ratios of 2.00 and 1.17.

C-101 at 40 kPa gives S14 at 520.94 K. Use hotter condensing steam
(about 543 K at 5.5 MPa), giving 22 K margin. [NIST methanol Antoine sets](https://webbook.nist.gov/cgi/cbook.cgi?ID=C67561&Mask=4)
give 315.78 K condensation, 7.63 K above water return (5 K minimum).
Use the high-temperature set at 500 K within its range for a hot-section
methanol/most volatile ester ratio of 153.64. This is a screening proxy
given the wide temperature span and supercritical pure methanol at the base.

C-102 at 5.3 kPa purges both esters and 1% of CHDM overhead (S16,
0.39502 kmol/h, condensed near 445.38 K). Keep lines hot to avoid DMT
deposition. Pump and cool CHDM bottoms from 459.50 K to S15 delivery
conditions. No heavy byproducts are modelled or removed. Total impurities
must stay below 1 wt% (about 14 kg/h), otherwise add a heavies separation.
A realistic pressure drop across 120 stages at 5.3 kPa overhead would raise
the C-102 base temperature and change the DMT/CHDM split.
Verify thermal stability and actual vacuum pressure drop before design.

For saturated liquid feed pinch and Fenske checks use distillate/bottom
light mole fractions 0.999/0.001 for methanol and 0.7544/0.0001 for
combined esters (balance rounds trace leakage to zero). Use the lower
ester/CHDM ratio at the C-102 base, DMT/CHDM = 1.212. Minimum reflux
and total-reflux stages are 0.007 and 2.74 for C-101, 118.01 and 53.76
for C-102. Screen at reflux 1 and 150 with 12 and 120 ideal stages.
These separate minima do not prove simultaneous performance. Small VLE
errors could eliminate the DMT split. Confirm with measured data.

Use overhead molar rate times (1 + reflux) times latent heat of 35 and
60 MJ/kmol respectively, with matching condenser loads. R-101 evaporates
water at 41 MJ/kmol plus 250 kW for feed heating. Per kg product allow
1.335 kWh steam, 1.814 kWh cooling (298 to 308 K) and 0.0875 kWh power.
No direct firing. Sensible loads beyond the allowance, losses and heat
integration remain unresolved. This is a partial utility inventory.

## D-005 Limits and next decision

The gate includes conditioning through product discharge. No waste credits.
Send aqueous condensate to treatment, hydrogen to flare and methanol bleed
and ester overhead to incineration. Treatment, emissions, catalyst loading, lifetime,
spent metals and regeneration remain gaps. Review hydrogen containment,
methanol ignition, blocked molten lines, exotherm protection and chromium
handling before equipment selection. Metallurgy awaits corrosion and
hydrogen service review. Line and instrument registers await detailed piping.

Next obtain measured VLE and hydrogen solubility for testing NRTL with
Henry constants and a real gas vapour model. Check for liquid phase splitting.
Obtain conversion versus space velocity, isomer distribution and deactivation
data for both beds before rating them. No matching open integrated consumption
range established. Keep the concept unreviewed pending those checks.

Use the shared global methanol market for purchased makeup. Disable automatic
Atlas substitution for this exchange because the competing recovered solvent
from thiamine-1 lacks a verified grade and triggers a strict ambiguity warning.
The shared open background uses methanol-1 as its supply proxy.
