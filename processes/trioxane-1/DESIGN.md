# Design decisions for issue #1450

## D-001 — Product and boundary

Coverage and process manifests on the local main baseline have no trioxane route.
Use the solution product of formaldehyde-1 (#169). Paraformaldehyde would need
a different finishing train. Stop before polymerisation (#808). The open POM
estimate could consume this inventory after review. The site is generic.
ASSUMED continuous production of 1,000 kg/h for 8,000 h/a gives 8 kt/a.
Count dry trioxane in the 348 K melt. Obtain a customer's water, acidity,
formaldehyde and benzene limits before specifying final drying or releasing product.

[JP3096202B2, Comparative Example 6](https://patents.google.com/patent/JP3096202B2/en)
was read in indexed English extracts only. Its sulfuric acid charge (2 wt%)
and benzene extraction inform the route. The reported 200 mL/h solvent for
42 g/h product implies 4.76 L/kg or about 4.2 kg/kg at ASSUMED 0.88 kg/L.
The laboratory run concentrated 50 wt% formalin to 60 wt% CH2O
and distilled the 17 wt% trioxane reactor overhead to 41 wt% before
benzene extraction. Here the concentrate is 65.7 wt% CH2O and the
16.34 wt% overhead goes directly to X101. We omit enrichment to screen
the simplest recycle train under ideal extraction. At fixed benzene per
tonne of product this sends about 2.5 times as much liquor to X101
(41/16.34). Verify solvent ratio, stages and recovery with tie lines
before ruling out the enrichment column. Ullmann, Formaldehyde, pub2,
DOI 10.1002/14356007.a11_619.pub2, sections 2.2 and 11.2.1 (pp. 26–27 for the
route), is an issue pointer only. No chapter data or drawings used.
Identity and formula checks use chemicals 1.5.2 by CAS, with formula masses
on rounded C/H/O weights 12.011/1.008/15.999. CPC 34160 provisionally treats
the product as an [oxygen heterocycle](https://unstats.un.org/unsd/classifications/Econ/Structure/Detail/EN/1074/34160).

Pervaporation would require membrane flux and lifetime data. Gas-phase
heteropoly acid catalysis might reduce aqueous evaporation but requires
a vapour feed and catalyst performance data. Scrap recovery adds sorting,
depolymerisation and additive removal. None share this full feed and
recovery basis.

## D-002 — ASSUMED splits and states

At nominal atmospheric pressure, C101 takes 2,040 kg/h liquid formalin at
323 K and 5,100 kg/h raffinate. Reject 1,020 kg/h water as condensate.
The resulting 65.7 wt% apparent CH2O goes to R101 at 365 K. Assume a boiling
acid inventory near 373 K. Residence time, pressure dependence, catalyst
replacement and kinetics are unresolved. Of 4,020 kg/h incoming CH2O,
1,000 becomes trioxane and 10 becomes methyl formate on a net atom basis.
This gives 25.12% pass conversion, 99.01% carbon selectivity and 98.04%
overall product yield on fresh CH2O. The remaining 10 kg/h fresh equivalent
leaves with methyl formate for vent treatment. Formic acid, methanol,
methylal and tetraoxane have no separate yield evidence here. The single
side reaction is a sensitivity allowance. Changing it to acid production
would require a new hydrogen balance and wash inventory.

Comparative Example 6 makes 42 g/h from 100 g/h of 50 wt% feed,
or 42/50 = 84% yield on CH2O. At that yield formalin consumption rises
to 1/(0.50 × 0.84) = 2.381 t/t, 17% above the optimistic 2.040 t/t.
This feed sensitivity leaves the fate of additional losses unspecified.

The condensed overhead at 313 K contains 16.34 wt% trioxane. X101 transfers
all monomer, methyl formate and 10 kg/h CH2O equivalent to the organic side,
returning 3,000 kg/h CH2O and 2,100 kg/h water. C201 returns all benzene.
C202 rejects the light ends. Their placement is bookkeeping across the
two columns. Volatile impurities could follow recycled benzene and require
a separate bleed. These ideal recoveries bound losses optimistically.
scripts/balance.py checks mass and C/H/O at every step and the gate to
1e-6 kg/h or kmol atoms/h before flowsheet rounding.

C101 and R101 use total formaldehyde equivalents. Hydration to methylene
glycol and oligomerisation are unresolved. X101 lacks measured tie lines.
C201 and C202 presume complete water rejection upstream, bypassing the
trioxane/water azeotrope. All five steps use specified splits. For a
predictive model obtain reactive VLE, azeotrope and ternary LLE data and
fit an activity model including hydration and acid effects. DWSIM 9.0.5
with NRTL ran only E101, pure condensate from 360 to 313 K at 101.325 kPa,
removing 71.16 kW. See process/simulation-run.json.

## D-003 — Steam screening

At 1 t/h, sensible heat is mass flow × cp × temperature rise and latent
heat is vapour flow × specific vaporisation duty. All properties and
boilup ratios below are ASSUMED screening values. Use cp of 3 kJ/(kg K)
for aqueous feeds and 2 for organics. No heat recovery, reaction heat,
hydration correction or credit for cooling products. Steam delivers
2.1 MJ/kg.

| Service | Sensible GJ/t | Latent GJ/t | Total GJ/t | t steam/t |
|---|---:|---:|---:|---:|
| C101 | 1.05264 | 2.32560 | 3.37824 | 1.61 |
| R101 | 0.14688 | 10.56800 | 10.71488 | 5.10 |
| C201 | 0.45228 | 2.15670 | 2.60898 | 1.24 |
| C202 | 0.03672 | 0.80000 | 0.83672 | 0.40 |

- C101 heats 2,040 kg/h from 323 K and 5,100 from 313 K to 365 K.
  Evaporate 1,020 kg/h water at 2,280 kJ/kg.
- R101 heats 6,120 kg/h from 365 to 373 K and evaporates the full
  overhead once. Use 2,260 kJ/kg for water, an effective 1,800 for
  aqueous CH2O equivalents and 400 for trioxane and methyl formate.
  The CH2O term needs reactive enthalpy data for validation.
- C201 heats 5,220 kg/h from 313 to 353 K and the 1,020 kg/h residue
  onward to 370 K. Allow 1.3 times recovered benzene for vapour
  including reflux at 395 kJ/kg.
- C202 heats 1,020 kg/h from 370 to an assumed 388 K boiling zone.
  Allow two kg of internal vapour per kg melt at 400 kJ/kg for
  stripping traces of lights. Both column boilups need separation data.

Total 17.539 GJ/t (4.872 kWh/kg) gives 8.35 t steam/t. Increasing
R101 duty alone by 20% adds 1.02 t/t. The total is about 7% below
[JP3096202B2](https://patents.google.com/patent/JP3096202B2/en)
Comparative Example 6 at 9 t/t, which includes the extra enrichment
column. Example 1 and Comparative Example 1 use resin catalyst and
o-dichlorobenzene and report 1.87 and 1.80 t/t respectively. These
laboratory routes differ in separation and recycle conditions. The
figures serve as comparisons only and cannot isolate a catalyst effect.

## D-004 — Inventory gaps and review

The vent is captured material awaiting treatment, with no atmospheric
release fraction assigned. Solvent makeup and fugitives, acid purge,
caustic wash and salts, residual organics in wastewater, pumps, fuel and
condenser loads remain gaps. Review benzene exposure and ignition control,
formaldehyde containment, acid corrosion and melt freezing before equipment
selection. Materials of construction remain open. Next obtain measured
partition and purge data and close the column energy balances before review.
No design approval or 3D release.

## D-008 — Utility interfaces

ASSUMED 450 kPa(a) steam at 420.8 K and cooling water at 298.15/308.15 K,
with nominal minimum approaches of 10 and 5 K respectively.
