# Coal conversion to pipeline synthetic natural gas

**P3 · Unreviewed discovery brief** for [#1392](https://github.com/ChemE-as-Code/process-library/issues/1392)
under [#174](https://github.com/ChemE-as-Code/process-library/issues/174)
and [#306](https://github.com/ChemE-as-Code/process-library/issues/306).
No process ID reserved.

## Route selection

Select **methane-rich synthetic natural gas (SNG)** sold at the plant pipeline meter.
The [NETL gasification handbook (PDF p. 62)](https://netl.doe.gov/sites/default/files/2026-02/Gasification%20Handbook.pdf#page=62)
identifies commercial production at Great Plains in Beulah, North Dakota,
from 1984 and lists 153 million standard cubic feet per day. This establishes
industrial deployment for the integrated route.

- [#1187, ENCOAL pyrolysis](1187-coal-pyrolysis.md) retains carbon in
  stabilised char and recovers liquid. Its demonstration used the gas internally.
- [#926, Shenhua direct liquefaction](926-coal-liquefaction.md) adds hydrogen
  to coal in solvent to produce liquid fuels including diesel blendstock.
- [#1305, coal gasification](1305-coal-gasification.md) stops at conditioned
  syngas for methanol. Great Plains uses sized lignite in Lurgi moving beds
  instead of a bituminous slurry in entrained flow. It also converts CO and
  residual CO₂ to methane, removes reaction water and delivers compressed fuel.
  The methanol feed ratio in #1305 therefore cannot define this product.

## Feed, product and yield evidence

The [Lignite Energy Council](https://lignite.com/great-plains-synfuels-plant-the-other-20-percent-of-the-lignite-industry/)
describes an upper size of 4 inches and diversion of fines below ¼ inch
to Antelope Valley Station. This gives a nominal 6.35–101.6 mm feed cut
(25.4 mm/inch). **OPEN** for a matched lignite lot are as-received moisture
and heating value, dry proximate and ultimate analyses, ash fusion behaviour,
caking tendency and the fraction rejected by screening.

[Dakota Gasification's product description](https://www.dakotagas.com/products/pipeline-and-liquefied-gases/synthetic-natural-gas)
reports about 975 Btu per standard cubic foot (scf) and production capability
of 170 million scf/day or more. Use the heating value as a typical quality
indicator. **OPEN** are the contractual limits for water, sulfur, CO₂ and
inerts, minimum methane fraction, delivery pressure, standard temperature
and pressure and gross versus net heating value.

The [operator's process description](https://www.dakotagas.com/about-us/gasification/gasification-process)
reports 18,000 tons/day charged across 14 gasifiers. **ASSUMED** these are
US short tons on an as-fed basis and the rate applies at NETL's listed output.
The calculated screening estimate is 153,000,000 scf/day ÷ 18,000 short tons/day
= **8,500 scf per short ton charged**. Multiplying by 975 Btu/scf gives
about 8.29 million Btu of SNG per short ton on the same assumed volume basis.
The operator's higher capability figure lacks a corresponding feed rate.
**OPEN** are simultaneous metered flows, syngas diversion to other products,
dry-coal yield and individual co-product recoveries.

## Proposed plant boundary

**ASSUMED** purchasing and utility split for a future balance, following
the operator and NETL process descriptions above.

1. Buy screened lignite at receipt. Exclude mining, upstream crushing,
   screening and fines combustion. Import electricity, makeup water,
   steam, oxygen, methanol solvent makeup and replacement catalysts.
   Leave air separation and utility generation outside. Count cooling
   circulation and heat recovery internally, with net makeup and purge.
2. Feed coal from above and oxygen and steam from below. Cool raw gas,
   separate tar and aqueous condensate, recover organics and ammonia,
   adjust hydrogen availability by sour water-gas shift and remove acid
   gases by Rectisol. Track sulfur breakthrough before nickel methanation.
3. Methanate cleaned gas, remove residual CO₂ as required, condense water,
   dry and compress SNG. End at custody transfer. Exclude pipeline transport
   and customer combustion.
4. Record recovered tar oil, phenols, ammonia and exported CO₂ as separate
   co-products where transferred for use. Keep downstream fertilizer
   production and CO₂ use outside. Meter any diverted synthesis gas separately.
   Count only exported quantities after internal reuse.
5. Send sulfur-bearing offgas to treatment and ash, spent catalyst, sludge
   and contaminated water purge to recovery or disposal. Report vented CO₂,
   methane leaks and flare or combustion emissions separately from captured
   carbon. **OPEN** are treatment destinations, discharge rates and the
   split between carbon export and release.

## Discovery metadata

[Kirk-Othmer](https://doi.org/10.1002/0471238961), *Coal Conversion Processes*
(chapter DOI, edition and sections **OPEN**), and
[Ullmann, Coal, pub4](https://doi.org/10.1002/14356007.a07_153.pub4)
(§9 conversion routes and §12 coal testing per the issue cross-reference)
identify the family and feed characterisation questions only. All quantitative
evidence above comes from open sources or the stated calculations.
