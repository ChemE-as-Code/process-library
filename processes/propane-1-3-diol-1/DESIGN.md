# Acrolein to 1,3-propanediol (PDO)

## D-001 — Product and boundary

Generic location, steady equivalent of parallel batch reduction trains. ASSUMED
8,000 h/a and 2,500 kg/h contained liquid PDO to tank at 313 K and 101 kPa(a).
The technical target is at least 99.5 wt%. The ideal cut has no modelled
impurity. Colour, carbonyls, moisture and polymer-grade suitability need assays.
All choices below and in the YAML are ASSUMED unless attributed or calculated.
Atomic masses use IUPAC abridged weights (2021), C 12.011, H 1.008, O 15.999.

Receive liquid from [acrolein-1](../acrolein-1/process.yaml), one kg delivered
per kg purchased. Use its rounded 97.12 wt% assay, folding 0.03 wt%
acetaldehyde into water for bulk closure. Inhibitor is trace and excluded.
Take 99.9 mol% gas as pure H2 at the 28.5 bar
hydrogen-1 boundary. Liquid process water enters once. No upstream synthesis,
storage, waste treatment or downstream polyester production is inside the gate.

[Glucose fermentation](../propane-1-3-diol-fermentation-1/) has separate
coverage (#2064). Glycerol fermentation and ethylene oxide hydroformylation
are open variants. Only the latter shares the aldehyde reduction concept.
3-Hydroxypropanal (HPA) stays internal. Propylene glycol (#678) is the
1,2-isomer. See #826 for acrolein and #835 for the aldehyde family.

## D-002 — Reaction basis

Read [CA2056681C](https://patents.google.com/patent/CA2056681C/en),
examples 10–12, public patent text. Example 11 supplies the H-form TP 208
acid resin bed, 16.9 wt% aqueous acrolein, 50 °C, 0.53/h LHSV and about
80% HPA selectivity. Its accessible text did not establish conversion at
this point. The patent description gives acrolein conversion of 30–90%
or more, preferably 40–90% and in particular 50–80%. Claim 8 specifies
30–90%.

The maintainer chose 40% conversion per pass (ASSUMED), below 50–80%,
to limit dimer formation by keeping per-pass conversion low and recycling
unreacted acrolein. The ASSUMED sensitivity band of 25–50% starts at 25%,
below the patent's 30% lower bound. At fixed selectivity the
unreacted/converted ratio spans 3 to 1 and is 1.5 here. The other 20% of
converted acrolein closes as half as many moles of the Diels–Alder dimer
3,4-dihydro-2H-pyran-2-carboxaldehyde. This is a C6H8O2 surrogate for
the entire residue-forming fraction, with no oligomer distribution.

Example 12 supplies the reduced-pressure strip at 65 °C, supported nickel
(Ni on alumina/silica), 55 °C and four hours with hydrogen falling from 150
to 105 bar. Use its complete conversion and 81% molar yield as selectivity.
ASSUMED all remaining HPA undergoes hydrogenolysis to propanol (19%,
sensitivity 0–19% of HPA with the balance of that loss unresolved outside
this case). It consumes two H2 and returns water. Exclude reversible
2-(2-hydroxyethyl)-1,3-dioxane formation from HPA and PDO because the
aqueous equilibrium and survival through evaporation are unknown. This
may overstate recovery. No kinetics or independent plant calibration.

## D-003 — Recycle and product recovery

Temperatures and absolute pressures in the flowsheet are ASSUMED stream
states except the example conditions above. Pumps, condensation, pressure
letdown, temperature conditioning and recycle compression are inside blocks.
U3 removes all unreacted acrolein with 0.03 kg water/kg acrolein and
returns 99% of that cut. The rest goes to enclosed destruction. U5
recovers excess gas (50% above consumption), returning 98% and bleeding
the rest to controlled disposal. U6 removes all water and propanol to
segregated treatment. U7 at 5 kPa recovers 99% of PDO overhead. Residue
goes to incineration without credit. Treat the dimer equivalent as
nonvolatile heavy material for this cut only. Actual monomeric dimer
could distil earlier or react over nickel. These splits require pilot data.

For each kg contained PDO, ideal pure feed minima are 56.064/76.095 =
0.7368 kg acrolein and 2.016/76.095 = 0.02649 kg hydrogen. Divide both by
0.99 product recovery and 0.81 reduction selectivity. Multiply acrolein by
1.015/(0.80 × 0.9712) for bleed, hydration and grade, giving 1.2003 kg
solution. Multiply hydrogen by 1.19 × 1.01 for hydrogenolysis and purge,
giving 0.03971 kg. No water recycle or integration credit.

The binary saturated-liquid screen in scripts/reflux.py assumes effective
light/heavy relative volatilities 50 (acrolein versus aqueous residue)
and 3 (PDO versus effective heavies). At the feed pinch the minimum
reflux ratios are 0.405 and 0.577. Chosen 1 and 2 exceed the minima by
147% and 247%, above a 25% screening margin. Neither the azeotrope nor
finite-stage purity follows from this approximation. U6 is an evaporator.

## D-004 — Utilities and uncertainty

scripts/balance.py sums stoichiometric liquid formation enthalpies at
298 K with gaseous elemental H2 at zero. Literature anchors in kJ/mol
are [water](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185&Mask=2)
(Cox et al., 1984), [PDO](https://webbook.nist.gov/cgi/cbook.cgi?ID=C504632&Mask=2)
(Knauth and Sabbah, 1990), [propanol](https://webbook.nist.gov/cgi/cbook.cgi?ID=C71238&Mask=2)
(Mosselman and Dekker, 1975) and [acrolein](https://webbook.nist.gov/cgi/cbook.cgi?ID=C107028&Mask=2)
(approximate combustion-derived value after Moureu and Boutaric, 1920).
HPA and dimer lack verified data. ASSUMED −420 and −300 respectively
allow modest exothermic hydration and cycloaddition. RX1 through RX4
give −14.17, −60, −60.8 and −168.37 kJ/mol reaction. Recheck before
cooling design, particularly the split of heat between beds.

ASSUMED MP steam at 1 MPa, 453 K. Sensible allowances use 4 kJ/kg/K
for aqueous feeds and 3 for dry organics. Single-effect evaporation
charges the whole condensate at 2,300 kJ/kg. Strip and finishing vapours
include reflux at 500 kJ/kg acrolein and 600 kJ/kg PDO, with entrained
water charged separately. Reject supplied heat plus reaction heat to
25/35 °C cooling (11.56 kWh/kg). Power allowance 2 kWh/kg fresh hydrogen
includes pumps, vacuum and compressors (0.0794 kWh/kg PDO). No direct fuel.
This duty estimate omits heats of mixing and detailed feed preheat.
ASSUMED annual changes of 40 t resin and 10 t supported nickel are order
of magnitude inventory allowances. Charge, life, regeneration, inhibitor
makeup, spent beds and disposal factors remain gaps.

## D-005 — Evidence limits and hazards

The DWSIM check stops before solving because no simulation specification
is supplied. No verified mixture package or fitted HPA and heavy surrogate
interactions were available for the reactive aqueous system. Use the
ADR 0027 balance until NRTL liquid data, hydrogen solubility, dimer
volatility, acetal equilibrium and batch performance are verified.
No claim of simulator convergence. Equipment, line and instrument registers
list proposed tags and connections only pending sizing and P&IDs.

[NIOSH](https://www.cdc.gov/niosh/npg/npgd0011.html) and
[IARC](https://www.ncbi.nlm.nih.gov/sites/books/NBK589593/) identify acute
inhalation injury, peroxide formation and runaway polymerisation risks.
Require contained transfer, leak detection and independent relief review.
Verify hydroquinone assay, storage limits and oxygen requirements with
the supplier. Distillation may leave overhead uninhibited. Review redosing,
residence limits, acid carryover and compatibility with nickel before
allowing recycle. Segregate the hydrogen system and assess gas ignition,
pressure isolation, spent nickel passivation and materials compatibility.

Discovery only, read status per #1424, no encyclopedia values used.
Ullmann's [Alcohols, Polyhydric](https://doi.org/10.1002/14356007.a01_305.pub2)
pub2 §2.3.5 p.270, [Aldehydes, Aliphatic](https://doi.org/10.1002/14356007.a01_321.pub3)
pub3 §4.3.1 p.19 and [Propanediols](https://doi.org/10.1002/14356007.a22_163.pub2)
pub2 §2 pp.7–11 are pointers only. Public sources support factual inputs,
with no licence assumed to redistribute source material.
