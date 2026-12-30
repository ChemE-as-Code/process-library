# Biocides — CMIT/MIT (3:1) in-can preservative concentrate

[Issue #1176](https://github.com/ChemE-as-Code/process-library/issues/1176) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

**Select the isothiazolinone concentrate.** "Biocides" is a use class, not a product: the encyclopedia chapter
listed on the issue is an application and regulation overview with no production route, so the product has to be
chosen first. The library already makes six biocidal actives — `glutaraldehyde-1`, `sodium-hypochlorite-1`,
`chlorine-dioxide-1`, `peracetic-acid-1`, `bromomethane-1` and `ortho-phenylphenol-1` — and
[brief #1576](1576-chlorinated-isocyanurates.md) proposes trichloroisocyanuric acid, while
[brief #952](952-disinfectants.md) takes the quaternary ammonium disinfectant. All of those are oxidising,
aldehyde-releasing, phenolic or surfactant types. The uncovered class with a documented industrial route is the
**isothiazolinones**: the reaction mass of 5-chloro-2-methyl-2H-isothiazol-3-one and 2-methyl-2H-isothiazol-3-one
in a 3:1 ratio, C(M)IT/MIT (3:1), CAS 55965-84-9, sold as a stabilised aqueous concentrate and used as an in-can
preservative (EU product-type 6) and as a slimicide and cooling-water biocide (PT 11, 12) [1].

**Deployment of the specific route is unverified.** Both process sources below are patents, one of them from a
producer (Bromine Compounds Ltd) [2], the other from SK Chemicals [3]; neither reports an operating plant. Keep **P3**.

## Product and boundary

The functional unit is **1 t of stabilised aqueous concentrate at the product tank**, with the contained active
stated separately: **150 kg of C(M)IT/MIT (3:1)**, that is 112.5 kg CMIT and 37.5 kg MIT (*calculated* from the
3:1 mass ratio that names the substance [1]).

- **Active concentration.** 15.0 wt% is the upper end of the 1.5–15 wt% range that [3] gives for the active in a
  stabilised isothiazolone composition, and the same source benchmarks impurity levels against a "15%
  composition". Lower grades (the cosmetic 1.5% class) are the same chemistry diluted further.
- **Stabiliser.** A water-soluble metal nitrate, 1–30 wt% of the composition and preferably 2–20 wt% [3]; magnesium
  nitrate is one of the salts named there. **ASSUMED** 100 kg/t as anhydrous Mg(NO₃)₂. This choice is bounded:
  the approved active substance must reach **579 g/kg on a theoretical calculated dry weight** [1], so the
  non-active dry matter cannot exceed 150/0.579 − 150 = **109.07 kg/t** (*calculated*). At 100 kg/t the concentrate
  assays 1,000 × 150/250 = **600 g/kg dry** (*calculated*), just above the floor. Hexahydrate stabiliser, or any
  neutralisation salt left in the product, consumes the same 109 kg/t allowance. The regulation notes that this
  purity is the one evaluated and that a marketed substance may differ if it is shown technically equivalent [1],
  so treat the ceiling as a design guide, not a limit.
- **Grade.** The regulation records that the active substance is manufactured as a technical concentrate with
  various solvents and stabilisers [1], so the sold form is a formulation, not a pure solid. CMIT is not supplied
  on its own: the chlorination gives the mixture and it is not separated [4].

Receive purchased **N-methyl-3-mercaptopropionamide (MMPA)** as a concentrated solution in the process solvent,
chlorine, process water and the stabiliser salt. Include continuous chlorination and cyclisation, degassing,
cooling crystallisation, filtration and solvent washing of the MIT·HCl cake, dissolution of the cake in cold
water, phase separation, pH adjustment and dilution to the sold strength [2]. Solvent recirculation and its
regeneration stay inside the boundary; solvent make-up crosses it.

Exclude the manufacture of MMPA, of chlorine and of the stabiliser; exclude utility generation, packaging,
distribution, and every downstream dilution into paint, detergent, cooling water or metalworking fluid. Separate
purification of MIT alone, which is done by purifying the technical mixture [4], is a different product and out
of scope. MMPA is understood to be made by amidation of a 3-mercaptopropionate ester with methylamine (the
subject of US 5,068,338 and US 6,479,701, neither read for this brief); that step and its balance stay **OPEN**
and would have to be sourced before the feed can be costed or the chain closed in the library.

## Route and scale evidence

**Route.** Ring closure is an oxidative cyclisation of an N-methyl-3-mercapto- or 3,3'-dithiodipropionamide with
chlorine; the chlorine both closes the ring and substitutes position 5, so the mixture — not either pure
component — is what the reaction makes [2, 3, 4]. Two substrates are documented:

| Variant | Substrate | What is published |
| --- | --- | --- |
| Thiol, continuous [2] | MMPA, 50–80% solution in a chlorinated solvent | Cl₂/MMPA molar 1.5–4.0 (preferred 2.0–3.2), 15–50 °C (preferred 25–35 °C), hold-up 0.1–30 min (preferred 1–3 min) in reactor 1, then a second stirred vessel above 2 min (preferably above 10 min) with an air or nitrogen blast that strips excess Cl₂ below 0.1 mol per mol of product; MMPA fully converted, total isothiazolone yield up to 90%, CMIT/MIT ratio set between 0.1 and 10 by the Cl₂ ratio, substrate concentration, hold-up and temperature. Chlorobenzene is preferred over toluene, which chlorinates. Cake washed and either vacuum-dried as the HCl salt or dissolved in cold water. |
| Disulfide, batch [3, 4] | N,N'-dimethyl-3,3'-dithiodipropionamide, CAS 999-72-4 | [4] identifies this as the industrial route with chlorine as oxidant. [3] runs it, and the thiol, against sulfuryl chloride at 5–20 °C in a two-solvent system to hold the 4,5-dichloro by-product below 100 ppm. |

The two differ by half a mole of chlorine per amide unit, because the disulfide bond is already oxidised
(balances below). [4] calls the disulfide the industrial route; [2] argues the continuous thiol route gives 25%
and more total isothiazolone than semi-batch operation at the same reagent ratio. **Route selection is the main
open point of this brief.**

**Scale.** CMIT and MIT appear on the US EPA and OECD high-production-volume lists, which implies above 454 t/a
in the United States and above 1,000 t/a in the OECD; each is registered in the EU at 10–100 t/a; and the volume
of CMIT introduced into Australia is reported in the 100–1,000 t/a band [4]. These are volumes of substance, not
plant nameplates, and the Australian figure counts imports. No producer capacity could be confirmed from an open
source. A plant on the order of a few kilotonnes of concentrate a year is consistent with these bands but is
**ASSUMED**.

**Regulatory standing.** C(M)IT/MIT (3:1) is an approved EU active substance for product-types 2, 4, 6, 11, 12
and 13, approved from 1 July 2017 and expiring 30 June 2027 [1]. It is a skin sensitiser, and the approval
conditions keep sensitising concentrations out of mixtures placed on the market for the general public, bar its
use in pulp and paper processing fluids unless the risk is shown acceptable, and require automated or
semi-automated loading in several uses [1]. The Australian poisons listing exempts rinse-off cosmetics only up to
0.0015% total CMIT + MIT and non-topical preparations up to 0.1% [4]. This matters for the boundary: the
saleable product is a professional concentrate dosed into an industrial fluid, and consumer-facing grades are
capped so low that formulation, not the concentrate, is where the restriction binds.

## Material balance

Reactions on the thiol substrate, with the chlorine both closing the ring and chlorinating position 5
(stoichiometry derived here, formulas from [4]):

- **MIT**: C₄H₉NOS + 2 Cl₂ → C₄H₅NOS + 4 HCl
- **CMIT**: C₄H₉NOS + 3 Cl₂ → C₄H₄ClNOS + 5 HCl
- **By-product** (4,5-dichloro-MIT, DCMIT, CAS 26542-23-4): C₄H₉NOS + 4 Cl₂ → C₄H₃Cl₂NOS + 6 HCl

Formula masses 119.182, 115.150, 149.592, 184.034, 70.90 and 36.458 kg/kmol (IUPAC atomic weights; the 115.15
and 149.6 of [4] agree). The product split is fixed by the 3:1 mass ratio: 0.75205 kmol CMIT and 0.32566 kmol
MIT per tonne of concentrate (*calculated*). **ASSUMED**: 90 mol% of the MMPA goes to the two actives — the
"up to 90%" of [2] — and all of the remaining 10% to DCMIT, which lumps the chloropropionamide and
over-chlorinated species that [2] lists separately. Chlorine is fed at the Cl₂/MMPA molar ratio of **2.9** of
[2, example 2(ii)], inside its preferred 2.0–3.2 window.

| Stream | kg per t concentrate | Basis |
| --- | ---: | --- |
| MMPA in | 142.71 | *calculated*, 1.19745 kmol at 90% selectivity |
| Chlorine in | 246.21 | *calculated*, 2.9 mol/mol MMPA [2] |
| Process water in | 750.00 | *calculated* by difference on the concentrate |
| Stabiliser in, Mg(NO₃)₂ | 100.00 | **ASSUMED** inside 2–20 wt% [3], under the 109.07 kg/t purity ceiling [1] |
| Concentrate out | 1,000.00 | 150 active + 100 stabiliser + 750 water |
| Hydrogen chloride out | 210.78 | *calculated*, 5.78135 kmol |
| Chlorine vented out | 6.11 | *calculated* as fed less consumed, 0.086 kmol |
| DCMIT and related by-products out | 22.04 | *calculated* from the 10% selectivity loss |
| Process solvent | recirculating | make-up **OPEN** |

Inputs and outputs each total **1,238.92 kg** (*calculated*; the rounded figures above add to 1,238.92 in and
1,238.93 out). The reactive subtotal closes at 388.92 kg in and out. Consistency checks:

- Chlorine consumed is 240.10 kg of the 246.21 fed, so 6.11 kg leaves with the degassing air — 0.086 kmol against
  the 0.1 mol per mol of product that [2] sets as the degassing target (0.120 kmol here), so the vent is inside it
  (*calculated*).
- Chlorine demand is **1.641 kg per kg of contained active** (*calculated*), the dominant purchased input.
- On the disulfide substrate the same actives and the same 90% selectivity need **141.51 kg** of
  N,N'-dimethyl-3,3'-dithiodipropionamide and **197.65 kg** of chlorine and make **167.12 kg** of HCl per tonne of
  concentrate (*calculated* from C₈H₁₆N₂O₂S₂ + 3 Cl₂ → 2 MIT + 6 HCl, + 5 Cl₂ → 2 CMIT + 8 HCl and
  + 7 Cl₂ → 2 DCMIT + 10 HCl), that is 18% less chlorine and 21% less acid. No excess ratio is published for that
  variant, so it is stated at stoichiometry and is not comparable with the fed 246.21 kg above.

**Where the acid and the effluent go.** The product of the chlorination is the MIT·HCl salt, filtered as a cake,
washed with fresh solvent and then dissolved in cold water; the washed cake still holds 30–60% wash solvent, which
the two-phase dissolution separates and returns [2]. Part of the HCl is stripped by the
air blast with the excess chlorine, the rest leaves in the aqueous phase. The balance routes **all** of it outside
the concentrate (**ASSUMED**): retaining it would make the product more acid than a 15% active solution can be.
Two sinks, both **ASSUMED**, bracket the duty: recovery as 31 wt% hydrochloric acid gives 679.9 kg/t of acid
solution, and caustic neutralisation needs 231.2 kg/t of NaOH and leaves 337.9 kg/t of NaCl in the effluent
(*calculated*). The second route would put chloride into the aqueous phase, where the 109 kg/t non-active dry
matter ceiling applies if any of it stays in the product. Wash-water volume, the split of HCl between vent and
liquor, the spent-solvent purge from the distillation or adsorption regeneration that [2] describes, and the fate
of the 22.04 kg of chlorinated by-products are all **OPEN**; the by-products arise dissolved in the solvent, so a
chlorinated-residue incineration sink is the likely destination.

## Energy basis

[2] states the chlorination exotherm as about 1,000 kcal per kg of MMPA converted completely to CMIT, and
requires pre-cooled solvent and chlorine plus external cooling of both the solvent unit and the reactor to hold
25–35 °C. Applying that figure to the whole MMPA feed gives **597 MJ/t of concentrate** of reaction heat to
remove at low temperature (*calculated*; **ASSUMED** uniform for the MIT and by-product reactions, so an
approximation). At 20–35 °C this is a chilled-water or ice-water duty, not a cooling-tower duty.

Everything else is **OPEN**: compression and metering of chlorine, agitation and pumping, the vacuum dryer when
the solid HCl salt is the sold form, the distillation or adsorption that regenerates the wash solvent, the vent
scrubber, and refrigeration coefficient of performance. No electricity figure for this chemistry was found in an
open source.

## Library links

| Library entry | Connection |
| --- | --- |
| `chlor-alkali-1` | Chlorine, 246.21 kg/t concentrate, and the caustic soda of the neutralisation variant, 231.2 kg/t. The single largest library-supplied input. |
| `hydrogen-chloride-1` | Reference point for the 210.78 kg/t of by-product HCl if it is recovered as acid rather than neutralised. |
| `methylamines-1` | Methylamine for the amidation that is understood to make MMPA, one step upstream of this boundary (route not verified here). |
| `acrylate-esters-1` | Methyl acrylate, the usual start of the 3-mercaptopropionate ester that is amidated to MMPA. Neither the ester nor the H₂S addition is in the library. |
| `glutaraldehyde-1`, `sodium-hypochlorite-1`, `chlorine-dioxide-1`, `peracetic-acid-1`, `bromomethane-1`, `ortho-phenylphenol-1` | The biocidal actives already covered. None is an isothiazolinone, which is why this class was selected. |
| [#1576 chlorinated isocyanurates](1576-chlorinated-isocyanurates.md), [#952 disinfectants](952-disinfectants.md) | The other biocide briefs: chlorine-release and quaternary ammonium products. |
| `chlorinated-residue-incineration-1`, `waste-incineration-1` | Sink for the spent chlorinated solvent purge and the chlorinated by-products. |
| `utility-chiller`, `utility-ice-water` | The 597 MJ/t of reaction heat is removed at 20–35 °C. |
| `utility-wwtp` and `lci/open/wastewater-treatment.yaml` → `wastewater-treatment` | Aqueous effluent after neutralisation; load unquantified. |
| `chemicals/chemicals.yaml` → `chlorine`, `chlorobenzene`, `magnesium-nitrate`, `methylamine`, `sodium-hydroxide`, `hydrogen-chloride` | Already registered. CMIT, MIT, the reaction mass and MMPA are not and would have to be added with a process. |
| `lci/open/` | **No proxy for an isothiazolinone or any other organic biocide.** The open background would resolve only the chlorine, caustic, solvent, incineration and wastewater lines; the active itself has no Tier-0 entry. |

## Open points

**Keep P3.** Before a process ID is reserved:

1. **Choose the substrate.** The disulfide is named as the industrial route [4]; the continuous thiol route has
   the published operating window and the better reported yield [2]. The decision changes chlorine demand by 18%
   and the acid load by 21%.
2. **Confirm the sold grade.** 15 wt% active with a nitrate stabiliser is taken from a patent range, not from a
   product specification. The split between a technical concentrate and the 1.5%-class dilutions, and whether
   magnesium nitrate, magnesium chloride or a copper salt is the stabiliser, needs a current open specification.
3. **Quality constraints as design constraints.** The 4,5-dichloro by-product and the nitrosamine precursors that
   the disulfide route generates are what both patents are about [2, 3]; they set the reactor hold-up, the
   degassing and the washing, so they belong in the design, not only in the product spec.
4. **Close the water, solvent and acid balance.** Wash water, solvent make-up and purge, the HCl split, the
   product pH and the effluent load are all unquantified here.
5. **Watch the approval date.** The EU approval expires 30 June 2027 [1]; renewal status and any change to the
   permitted uses decide whether this product is still the right representative when a process is built.
6. **Find deployment evidence.** No operating plant, capacity or route attribution could be confirmed from an
   open source, which is why the issue's deployment evidence stays unverified.

## Source register

1. Commission Implementing Regulation (EU) 2016/131 of 1 February 2016 approving C(M)IT/MIT (3:1) as an existing
   active substance for product-types 2, 4, 6, 11, 12 and 13, OJ L 28, 4.2.2016. Read from the
   [assimilated UK copy](https://www.legislation.gov.uk/eur/2016/131/data.htm?view=plain) because EUR-Lex refused
   automated access; legislation.gov.uk material is Open Government Licence v3.0, the EU original is reusable
   under Decision 2011/833/EU. Annex specification, approval dates and use conditions only, in our own words.
2. [US 5,315,008](https://patents.google.com/patent/US5315008A/en) (Bromine Compounds Ltd, granted 24 May 1994),
   "Process for the preparation of isothiazolone". Continuous chlorination of MMPA: reagent ratios, temperatures,
   hold-up times, degassing target, solvent choice, cake handling, by-product list and the reaction exotherm.
   Patent text, facts only.
3. [US 6,376,680 B1](https://patents.google.com/patent/US6376680B1/en) (SK Chemicals Co. Ltd, granted 23 April
   2002), "Process for the preparation of 3-isothiazolone mixture and composition comprising the mixture".
   Sulfuryl chloride variant at 5–20 °C in a two-solvent system, and the composition ranges of the stabilised
   aqueous concentrate (active 1.5–15 wt%, metal nitrate stabiliser 1–30 wt%, preferably 2–20 wt%). Patent text,
   facts only.
4. NICNAS (Australia), [Methylisothiazolinone preservatives and industrial biocides: environment tier II
   assessment](https://web.archive.org/web/20251207014705/https://www.industrialchemicals.gov.au/sites/default/files/Methylisothiazolinone%20preservatives%20and%20industrial%20biocides_%20Environment%20tier%20II%20assessment.pdf),
   16 June 2020 (IMAP framework; read from the Internet Archive copy, the publisher's site refuses automated
   requests). Australian Government publication whose own notice cautions that third-party material in it may be
   copyright; used for individual facts only, in our own words: the industrial route via the disulfide with
   chlorine, the identity and molecular masses of MIT, CMIT and their hydrochlorides, that CMIT is supplied only
   as the mixture, the HPV and REACH volume bands and the Australian introduction band, and the poisons-standard
   concentration limits.

Both patent full texts were read from the public PDF of the patent office record. Leads left unopened: the
French competent authority's BPR assessment report and the ECHA Biocidal Products Committee opinions behind [1],
which would give the technical-concentrate composition, and the EU Union authorisations of CMIT/MIT product
families, which would give authorised product concentrations. No licensed inventory, encyclopedia or commercial
database value was used. All calculations and prose are original; no third-party table, figure or passage is
reproduced.
