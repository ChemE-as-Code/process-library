# Food-grade isomalt from sucrose

[Issue #704](https://github.com/ChemE-as-Code/process-library/issues/704) · #174 · P3.
Unreviewed discovery brief. Maturity unassessed.

## Plant gate and grade

**ASSUMED boundary.** Receive refined sucrose solution and hydrogen. Include
feed conditioning, enzymatic conversion and intermediate recovery on site.
Buying isomaltulose would hide the sucrose lost to other sugars and the water
removed during intermediate purification. Exclude sugar manufacture, hydrogen
production, intermediate sales, speciality blends, isomer enrichment and packaging.

Deliver bulk crystalline isomalt (INS 953). JECFA [1] specifies at least
98 mass % hydrogenated mono- and disaccharides on an anhydrous basis,
including at least 86 mass % of total dry matter as glucosylmannitol
(1,1-GPM) plus glucosylsorbitol (1,6-GPS). Water by Karl Fischer is at most
7 mass % as supplied. GPM can crystallise as a dihydrate. Count its water
once in the water balance. The combined assay leaves the individual split open.

## Proposed operations

1. **Isomerisation.** Pass conditioned syrup through a column of immobilised
   whole cells [2]. Sucrose isomerase rearranges sucrose to isomaltulose.
   **ASSUMED** concentrate the liquor, crystallise and wash the intermediate
   and redissolve it for hydrogenation. Track trehalulose and residual sucrose
   in the mother liquor separately to quantify carryover into the reactor.
2. **Hydrogenation.** Compress hydrogen and contact aqueous isomaltulose
   with a supported catalyst in a fixed bed (**ASSUMED** configuration).
   Reduction gives both GPM and GPS [3, 4]. Separate excess gas and polish
   the liquor to remove metal residues. The Ru process in [3] supports the
   reaction sequence, including enzymatic feed preparation. Its enriched
   product cases do not establish the split for this grade.
3. **Finishing.** Concentrate the purified syrup and recover crystalline
   powder [4]. **ASSUMED** use seeded crystallisation followed by drying.
   Check the recovered solids for both isomers and total water before release.

## Ideal demand per tonne of contained anhydrous isomalt

**ASSUMED** complete conversion and selectivity in both stages, complete
recovery and no hydrogen losses for this stoichiometric limit only.
Isomerisation preserves C₁₂H₂₂O₁₁. Each molecule then consumes one H₂
to form C₁₂H₂₄O₁₁ [1, 3], independent of which isomer forms.

Using C = 12.011, H = 1.008 and O = 15.999 [5], in kg/kmol the sugar
mass is 12 × 12.011 + 22 × 1.008 + 11 × 15.999 = 342.297,
hydrogen is 2 × 1.008 = 2.016 and either dry product is 344.313.

- Dry sucrose equivalent = 1,000 × 342.297 / 344.313 = **994.145 kg**.
- Net hydrogen uptake = 1,000 × 2.016 / 344.313 = **5.855 kg**.
- Mass residual (inputs less output, rounded to nearest gram)
  = 994.145 + 5.855 − 1,000.000 = **0.000 kg**.

For a tonne shipped, multiply these demands by (1 − water mass fraction)
times the combined dry GPM/GPS mass fraction. Other hydrogenated sugars
require their own feed balance. Neither specification limit is a measured yield.

## Equipment overlap

[Sorbitol](702-sorbitol.md) shares fixed-bed gas–liquid contacting and
syrup concentration, with a liquid base grade. [Mannitol](703-mannitol.md)
adds selective crystal recovery from mixed polyols. [Xylitol](707-xylitol.md)
shares crystal washing and drying but uses a slurry reactor with catalyst
separation. All three require hydrogen supply and reaction heat removal.
Isomaltulose has one reducible group per disaccharide, so hydrogen uptake
per dry tonne is lower than for monosaccharide reduction. Size cooling and
compression independently. [Erythritol](708-erythritol.md) shares downstream
concentration and crystal finishing but uses aerobic fermentation without
a hydrogenation duty.

## OPEN before modelling

- Measure conversion, selectivity and biocatalyst life on the chosen syrup.
- Compare Ni and Ru for hydrogenation conversion, GPM/GPS split, catalyst
  life, metal loss to product and waste, gas purge and cooling duty.
- Establish both crystallisation yields, mother liquor recycle and purge,
  actual hydrate content and full food-grade release criteria.
- Close the water balance using feed solids and cake moisture to determine
  evaporation and drying duties separately.
- Quantify wastewater flow, organic load and metals from purges, washing,
  polishing and cleaning.

## Source register

Public records used for facts only. No open reuse licence assumed for the
JECFA document, patent publications or atomic weight reference.

1. [FAO/WHO JECFA, Isomalt](https://www.fao.org/fileadmin/user_upload/jecfa_additives/docs/Monograph1/Additive-241.pdf), definition, formulae, assay and water test.
2. [US20160160251A1](https://patents.google.com/patent/US20160160251A1/en), immobilised-cell column examples.
3. [US20220119436A1](https://patents.google.com/patent/US20220119436A1/en), enzymatic origin of the feed and continuous Ru hydrogenation.
4. [US8007850B2](https://patents.google.com/patent/US8007850B2/en), background on isomer distribution and crystalline powder production.
5. [CIAAW, abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm), calculation inputs.

[Kirk-Othmer](https://doi.org/10.1002/0471238961.1921070112012319.a01.pub2)
and [Ullmann’s](https://doi.org/10.1002/14356007.a25_413.pub3) are proprietary
bibliographic pointers only. No process data taken from either chapter.
