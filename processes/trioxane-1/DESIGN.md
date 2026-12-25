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
This is a laboratory comparison. Ullmann, Formaldehyde, pub2,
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

ASSUMED effective heat loads include approximate sensible heating and
boilup. No heat recovery or reaction heat credit. Divide by 2.1 MJ/kg
delivered steam (ASSUMED).

| Service | Load basis per tonne | GJ/t | t steam/t |
|---|---|---:|---:|
| Concentration | 1.02 t water at 2.5 MJ/kg | 2.55 | 1.21 |
| Reactive still | 6.12 t overhead at 1.8 MJ/kg | 11.016 | 5.25 |
| Solvent recovery | 4.2 t benzene at 0.6 MJ/kg | 2.52 | 1.20 |
| Purification | 1 t melt at 1.2 MJ/kg | 1.2 | 0.57 |

Total 4.802 kWh/kg or 8.23 t/t is about 9% below the 9 t/t of JP3096202B2
Comparative Example 6. Its steam rate was withheld from the calculation.
Solvent choice is shared and scale, reflux and steam conditions differ or
are uncertain. This checks magnitude only. A 20% increase in still duty
alone adds 1.05 t/t.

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
