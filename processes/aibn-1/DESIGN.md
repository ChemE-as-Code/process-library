# AIBN production boundary

## Scope and overlap

For #1604 under #306 and #174, select 2,2'-azobis(isobutyronitrile)
(CAS 78-67-1) as the merchant polymerisation initiator. The original
coverage register had no AIBN production entry. The local issue records
and process manifests distinguish these neighbours.

- [Hydrazine](../hydrazine-1/DESIGN.md), [acetone](../acetone-1/process.yaml)
  and [hydrogen cyanide](../hydrogen-cyanide-1/process.yaml) (#1445)
  supply feed interfaces. Their production stays upstream.
- Methyl-methacrylate-1 forms acetone cyanohydrin internally. Assume no
  merchant transfer. Purchasing that intermediate would move HCN conversion
  upstream and require a separate impurity specification.
- [Polyvinyl alcohol](../polyvinyl-alcohol-1/DESIGN.md) consumes AIBN.
  Polymerisation and foam applications stay downstream. Azodicarbonamide
  (#1526) shares hydrazine and oxidation operations but uses urea and
  gives a different blowing agent.
- Methyl ethyl ketone and methyl isobutyl ketone homologues, water-soluble
  grades and liquid variants need separate recovery and safety reviews.

## Route decision

Use the following net balances. The first includes formation of acetone
cyanohydrin in the boundary. It implies no particular charging sequence.

    N2H4 + 2 C3H6O + 2 HCN → C8H14N4 + 2 H2O
    C8H14N4 + Cl2 → C8H12N4 + 2 HCl
    C8H14N4 + H2O2 → C8H12N4 + 2 H2O   (alternative, catalytic bromide)

Select gaseous chlorine from chlor-alkali-1 for the reference case.
[CN103896808A](https://patents.google.com/patent/CN103896808A/en)
(2014, claim 1) links the cyanohydrin route to alcohol recrystallisation.
In embodiment step 4, chilled brine keeps chlorine oxidation below 20 °C.
The crude product is washed to pH 7. In step 5, the product is
recrystallised from methanol or ethanol by cooling to 0–2 °C, then
recovered by centrifugation. The English translation conflicts with the
title on product names. Verify terminology against the original.

Peroxide from hydrogen-peroxide-1 avoids the stoichiometric chloride load
but leaves oxidant compatibility, bromide losses, catalyst lifetime and
possible acidic purge unresolved.
[RU2243211C2](https://patents.google.com/patent/RU2243211C2/en), Example 1,
describes condensation of acetone cyanohydrin with hydrazine hydrate for
4 h at 30–35 °C, followed by peroxide oxidation at pH 1–2 with the
temperature held at 15–20 °C. Each route's conditions come from a single
patent and do not establish design limits.

For the peroxide route, RU2243211C2 Example 3
reports 94.5% of theoretical AIBN on hydrazine with sodium bromide,
metavanadate and a surfactant. This laboratory comparison cannot supply
a chlorine-route yield or establish performance with bromide alone.

## Computed material check

Generic site, annual throughput and operating hours open. ASSUMED ideal
conversion, selectivity and recovery on 1,000 kg dry active equivalent.
Use rounded atomic masses (ASSUMED calculation convention, kg/kmol)
C 12.011, H 1.008, N 14.007, O 15.999 and Cl 35.45. Multiply each
coefficient times molecular mass by 1000 / 164.212 kmol.

| Stream | kg per basis |
|---|---:|
| N2H4 active | 195.15 |
| Liquid acetone | 707.38 |
| Liquid HCN active | 329.16 |
| Chlorine | 431.76 |
| Internal hydrazodiisobutyronitrile | 1012.28 |
| AIBN | 1000.00 |
| Reaction water | 219.41 |
| HCl equivalent in spent liquor | 444.04 |

Active inputs and outputs each total 1663.45 kg rounded. At the upstream
64 wt% N2H4 interface, 195.15 / 0.64 gives 304.92 kg solution including
109.77 kg water. At the upstream 99.5 wt% stabilised HCN interface,
329.16 / 0.995 gives 330.81 kg liquid. Track the balance as unspecified
carrier and stabiliser. Acetone and chlorine are ASSUMED pure. Wash water,
solvent and treatment chemicals remain outside this reaction check.

## Recovery and safeguards

ASSUMED batch concept. Include closed HCN receipt, monitoring, isolation,
vent capture and segregated cyanide drains. Toxic vapour release requires
independent containment. Keep cyanide residues away from acidic liquor and
oxidants. Require a residual cyanide acceptance test before transfer from
condensation to aqueous slurry oxidation. Include chlorine containment and
scrubbing, acid collection for treatment without sales credit and separate
solvent recovery.

The background of CN103896808A describes 8–12 wt% by-product hydrochloric
acid as difficult to sell and usually neutralised. At that single-patent
concentration, collecting all 444 kg HCl per tonne of AIBN gives about
3.7–5.6 t of dilute acid (444 / 0.12 to 444 / 0.08 kg). The patent uses
this acid to neutralise crude hydrazine from the urea process. Our purified
hydrazine hydrate feed leaves no such stream on site.
Neutralisation would create a chloride brine whose
quantity depends on base choice and excess acid.

Separate crude solids, evaluate alcohol recrystallisation with chilled
brine, filter and wash crystals, then dry under temperature control,
pack and hold cold through dispatch. Confirm assay, moisture, residual
solvent, cyanide, chloride, particle size and package mass with the buyer.
Do not recycle mother liquor until impurity accumulation is quantified.

[Wako AIBN](https://specchem-wako.fujifilm.com/europe/en/oil-soluble-azo-initiators/AIBN.htm)
(properties and Packaging & Storage, AIBN column) specifies storage below
20 °C and reports a self-accelerating decomposition temperature of 50 °C.
Adopt the storage requirement provisionally subject to package qualification.
Neither value defines a dryer limit. A [Texas A&M thermal study](https://oaktrust.library.tamu.edu/server/api/core/bitstreams/937e28a5-cc8d-4d8a-8657-84a8c5310962/content#page=121)
(chapter 6, discussion before Fig. 6.4, unverified, indexed excerpt only) reports
apparent decomposition around 94 °C at 4 °C/min with overlapping melting.
Onset depends on test conditions. Set no drying temperature until calorimetry
on wet cake and dry powder, heat removal failure analysis and residence
time tests establish limits. Assess exothermic runaway, nitrogen evolution,
pressure relief, dust ignition and loss of refrigeration through storage.

## Review decisions and next deliverable

Retain a concept brief pending human review. Next prepare a block flow
diagram after confirming grade, capacity, HCN interface, acid disposal,
solvent and thermal limits. For the chlorine route, obtain per-pass and
overall yields, operating pressure, oxidation time, side reaction data,
recovery losses, purge splits and a validated drying temperature limit.
Screen electrolyte NRTL for aqueous
speciation and vapour equilibrium against measured data. Obtain crystal
solubilities, liquid phase splits and decomposition kinetics independently.
Check materials against wet chlorine, acid and cyanide service. Meter or
estimate refrigeration, cooling, solvent recovery steam, dryer heat, fuel
and power separately. No plant consumption benchmark is established.

References in the manifest record reading status. The Ullmann pointer
supports discovery only. Use original calculations and cited facts only,
with no republication of source text, tables or licensed design data.
