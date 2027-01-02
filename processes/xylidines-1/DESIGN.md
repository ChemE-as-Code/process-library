# 2,4-Xylidine from m-xylene

Proposed discovery brief for #1540, milestones 1–2. Human acceptance is pending.
The reference product is the free base with both methyl groups on the ring.

## Evidence and route selection

Open sources read in part. Patent identifiers specify publication versions.
Locators refer to searchable HTML sections without fixed pagination or DOI.
Only identity facts and independently summarised observations are used.
No values or content were taken from Ullmann's or other licensed sources.

- [CN1944393A](https://patents.google.com/patent/CN1944393A/en), translated
  description, reactor (3) composition and vacuum columns through (9).
  The m-xylene case reports 65–77% 4-nitro versus 15–27% 2-nitro and a
  minor 5-nitro fraction. The reported 4-nitro distillate exceeds 99.5%
  purity. These ranges describe crude composition, not isolated yields.
  This favours **2,4-xylidine** over 2,6 for the same feed. Replacing the
  nitro group at position 4 by amino and numbering from amino puts the
  methyls at 2 and 4.
- [US6703532B2](https://patents.google.com/patent/US6703532B2/en), prior
  art discussion of nitration media. Different media give different
  isomer distributions. Their splits cannot size this mixed-acid train.
- [CN101863777B](https://patents.google.com/patent/CN101863777B/en),
  translated claim 1 and example with 7.5 g nitro feed. The stirred
  liquid-phase nickel example reports 99% yield after two hours at
  100 °C and 2 MPa with water and a large product charge. Use this
  as a reduction benchmark only. Verify pressure convention and how
  initial amine was deducted before using any net yield.
- [US4375560A](https://patents.google.com/patent/US4375560A/en), background
  on pressurised 3,5-xylenol amination. The patent's own oxime process is
  outside scope. This precedent does not demonstrate 2,4 performance.
- [PubChem CID 7250](https://pubchem.ncbi.nlm.nih.gov/compound/7250) and
  [NIST SRD 69](https://webbook.nist.gov/cgi/cbook.cgi?ID=95-68-1),
  identity excerpts for the registry, including the PubChem ChEBI cross-reference.

Select mixed-acid nitration and rectification before catalytic reduction.
This keeps competing isomers out of the hydrogenator. Screen nickel in
water/product first given the example above. Solvent-free Pd/C remains
a candidate requiring comparable catalyst and selectivity evidence.
Historical iron/acid reduction would introduce iron-bearing waste.

Alternatively, aminate the matching xylenol with excess ammonia at elevated
pressure. Screen alumina and hydrogen-transfer catalysts separately (ASSUMED
options). This avoids the nitro split, attractive for poorly represented
2,6 and 3,5 isomers, but requires pure xylenol, ammonia recovery and
compression. The net substitution is C8H10O + NH3 → C8H11N + H2O.
Compare it with the nitration route per tonne of contained 2,4-xylidine at the
grade below. Track fresh aromatic feed, rejected isomers, hydrogen or ammonia
and water leaving the gate, excluding manufacture of the purchased feeds.

## Overlap and supply

Checked coverage.yaml, process folders and chemicals/chemicals.yaml against
the related scopes listed in #1540. No xylidine producer was found.
n-n-dimethylaniline-1 methylates nitrogen. Toluidines (#1261) have one
ring methyl. #844 covers the broader amines family and #933 concerns
the alternative phenol feed.

- btx-1 supplies mixed xylenes. p-xylene-1 (#1102) targets para.
  No library separation supplies isolated o- or m-xylene. The existing
  m-xylene registry entry is a purchased feed here.
- nitric-acid-1 and sulfuric-acid-1 offer aqueous acid interfaces
  (60 and 98.5 wt% respectively). Check the mixed-acid water balance.
- nitrobenzene-1 provides acid decanting, vacuum reconcentration, wash
  and hydrocarbon recovery concepts. Xylene requires its own split data.
- aniline-1 (#148) suggests hydrogen recycle, decanting, water stripping
  and amine drying. Its vapour-phase fixed bed cannot establish slurry
  kinetics. hydrogen-1 is a potential gas supplier.

## Proposed battery limits

ASSUMED comparison basis, geography unspecified, 1,000 t/year contained
2,4-xylidine over 8,000 operating hours (125 kg/h annual average).
Receive liquid m-xylene ≥99.5 wt%, liquid acids at the above strengths
and gaseous H2 ≥99.9 mol%. Deliver liquid free base ≥99 wt% in closed
storage. These are screening targets. Trace specifications remain open.

Include cooled nitration, acid separation and reconcentration with recycle
and bleed, organic washing, xylene recovery and recycle, vacuum rectification
and segregation of other nitro cuts and heavy residues. Include stirred
hydrogenation, gas disengagement with recycle and purge, catalyst separation,
water decanting and stripping, drying and final rectification. Include
vent capture and wash effluent collection. Export segregated wastes to
external treatment without credit for other isomers. Exclude upstream feed
and utility production, distribution and downstream derivatives.

## Theoretical check per tonne of contained product

1. C8H10 + HNO3 → C8H9NO2 + H2O (each side C8 H11 N1 O3).
2. C8H9NO2 + 3 H2 → C8H11N + 2 H2O (each side C8 H15 N1 O2).

ASSUMED ideal limit of complete conversion, 100% target selectivity and
full recovery in both steps. Rounded atomic masses used for arithmetic
(C 12.011, H 1.008, N 14.007, O 15.999) give n = 1,000 / 121.183 kmol.
Multiplying n by kg/kmol gives the following pure-component masses in kg.

- m-Xylene 106.168n = 876.10 and HNO3 63.012n = 519.97
  (866.62 kg of 60 wt% solution).
- Internal 4-nitro-m-xylene 151.165n = 1,247.41.
- Hydrogen 3 × 2.016n = 49.91.
- Reaction water 18.015n + 36.030n = 148.66 + 297.32 = 445.98,
  excluding feed and wash water.

Inputs total 1,445.98 kg against 1,000 kg amine and 445.98 kg water.
Sulfuric acid circulates. Makeup depends on losses. Actual xylene demand
is 876.10 divided by overall molar yield on fresh pure xylene, then by
feed mass fraction for purchased material. Neither crude composition nor
the reduction example establishes that overall yield.

## Open points for review

1. Agree capacity, location, operating schedule, impurity limits and
   disposition of the 2-nitro and minor cuts. Obtain an integrated plant benchmark.
2. Establish nitration kinetics, overnitration, acid purge, per-pass and
   overall conversions, isomer recoveries and heat removal requirements.
3. Compare catalyst life, gas transfer, residence time, hydrogen purge,
   ring hydrogenation and incomplete reduction products on actual feed.
4. Test NRTL for organic/water VLE and LLE and electrolyte NRTL for acids
   (ASSUMED starting methods). Obtain binary data, nitro relative
   volatilities, hydrogen solubility and degradation limits.
5. Quantify steam, cooling, electricity, compression and fuel per tonne,
   wastewater loading, spent catalyst and NOx/organic vent treatment.
   Review corrosion materials, runaway protection, hydrogen ignition,
   catalyst handling and toxic amine containment before design.
6. Seek human acceptance of this brief and record review in the project
   tracker. Next proposed deliverable is a BFD showing separate isomer
   outlets and recycles. No automatic progression to modelling or 3D.
