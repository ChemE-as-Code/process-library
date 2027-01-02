---
stage: design-brief/v1
issue: 1176
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: agrochemicals
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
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
producer (Bromine Compounds Ltd) [2], the other from SK Chemicals [3]; neither reports an operating plant. The
product grade, by contrast, is taken from registered product specifications [5]. Keep **P3**.

## Product and boundary

The functional unit is **1 t of stabilised aqueous concentrate at the product tank**, with the contained active
stated separately. The grade is the formulator concentrate of the registered open specification [5]:

| Registered concentrate [5] | CMIT | MIT | Other ingredients | CMIT:MIT by mass |
| --- | ---: | ---: | ---: | ---: |
| Clear Control 14% M, EPA Reg. 69470-39 (2020) | 10.75% | 3.60% | 85.65% | 2.99 (*calculated*) |
| Kathon 886 MW Concentrate, EPA Reg. 707-129 (2000) | 10.4% | 3.7% | 85.9% | 2.81 (*calculated*) |

**Select the first**: it is the current record of the two, and its label restricts the product to use by
manufacturers formulating industrial microbicides, which is exactly the saleable concentrate this brief is about.
So the functional unit carries **143.5 kg of active, 107.5 kg CMIT and 36.0 kg MIT**, a 2.99:1 mass ratio that
agrees with the 3:1 of the substance name [1]. Both labels also record that the concentrate is corrosive to mild
steel and that it slowly evolves gas, largely carbon dioxide, so the sold form is acidic and partly neutralised,
not a neutral solution [5].

- **Non-active dry matter is capped.** The approved active substance must reach **579 g/kg on a theoretical
  calculated dry weight** [1], so the stabiliser and any neutralisation salt together cannot exceed
  143.5/0.579 − 143.5 = **104.34 kg/t** (*calculated*). The regulation notes that this purity is the one
  evaluated and that a marketed substance may differ if shown technically equivalent [1], so treat it as a design
  guide. The labels do not break the 85.65% of other ingredients down into water, stabiliser and salt — that split
  is reconstructed below from the chemistry and stays **ASSUMED**.
- **Stabiliser.** A water-soluble metal nitrate, 1–30 wt% of the composition and preferably 2–20 wt% [3];
  magnesium nitrate is one of the salts named there. **ASSUMED** 50 kg/t as anhydrous Mg(NO₃)₂, which leaves room
  under the cap for the 49.09 kg/t of magnesium chloride that the acid neutralisation puts into the product
  (balance below): 143.5 + 49.09 + 50 = 242.59 kg of dry solids, **591.5 g/kg active on a dry basis**
  (*calculated*), above the floor.
- **Grade.** The regulation records that the active substance is manufactured as a technical concentrate with
  various solvents and stabilisers [1], so the sold form is a formulation, not a pure solid. CMIT is not supplied
  on its own: the chlorination gives the mixture and it is not separated [4].

Receive purchased **N-methyl-3-mercaptopropionamide (MMPA)** as a concentrated solution in the process solvent,
chlorine, process water, the stabiliser salt and the two bases used to neutralise the acid. Include continuous
chlorination and cyclisation, degassing, cooling crystallisation, filtration and solvent washing of the MIT·HCl
cake, dissolution of the cake in cold water, phase separation, pH adjustment and dilution to the sold strength
[2], **and the vent scrubber that takes the stripped acid and chlorine**. Solvent recirculation and its
regeneration stay inside the boundary; solvent make-up crosses it.

Exclude the manufacture of MMPA, of chlorine, of the bases and of the stabiliser; exclude utility generation,
packaging, distribution, and every downstream dilution into paint, detergent, cooling water or metalworking
fluid. Separate purification of MIT alone, which is done by purifying the technical mixture [4], is a different
product and out of scope. MMPA is understood to be made by amidation of a 3-mercaptopropionate ester with
methylamine (the subject of US 5,068,338 and US 6,479,701, neither read for this brief); that step and its balance
stay **OPEN** and would have to be sourced before the feed can be costed or the chain closed in the library.

## Route and scale evidence

**Route.** Ring closure is an oxidative cyclisation of an N-methyl-3-mercapto- or 3,3'-dithiodipropionamide with
chlorine; the chlorine both closes the ring and substitutes position 5, so the mixture — not either pure
component — is what the reaction makes [2, 3, 4]. Two substrates are documented:

| Variant | Substrate | What is published |
| --- | --- | --- |
| Thiol, continuous [2] | MMPA, 50–80% solution in a chlorinated solvent | Cl₂/MMPA molar 1.5–4.0 (preferred 2.0–3.2), 15–50 °C (preferred 25–35 °C), hold-up 0.1–30 min (preferred 1–3 min) in reactor 1, then a second stirred vessel above 2 min (preferably above 10 min) with an air or nitrogen blast that strips chlorine and excess HCl; MMPA fully converted, total isothiazolone yield up to 90%, CMIT/MIT ratio set between 0.1 and 10 by the Cl₂ ratio, substrate concentration, hold-up and temperature. Chlorobenzene is preferred over toluene, which chlorinates. Cake washed and either vacuum-dried as the HCl salt or dissolved in cold water. |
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
saleable product is a professional concentrate dosed into an industrial fluid — the US label's formulator-only
restriction says the same [5] — and consumer-facing grades are capped so low that formulation, not the
concentrate, is where the restriction binds.

## Material balance

Reactions on the thiol substrate, with the chlorine both closing the ring and chlorinating position 5
(stoichiometry derived here, formulas from [4]):

- **MIT**: C₄H₉NOS + 2 Cl₂ → C₄H₅NOS + 4 HCl
- **CMIT**: C₄H₉NOS + 3 Cl₂ → C₄H₄ClNOS + 5 HCl
- **By-product** (4,5-dichloro-MIT, DCMIT, CAS 26542-23-4): C₄H₉NOS + 4 Cl₂ → C₄H₃Cl₂NOS + 6 HCl

Formula masses 119.182, 115.150, 149.592, 184.034, 70.90 and 36.458 kg/kmol (IUPAC atomic weights; the 115.15
and 149.6 of [4] agree). The labelled product fixes the split at 0.71862 kmol CMIT and 0.31264 kmol MIT per tonne
of concentrate (*calculated* from [5]). **ASSUMED**: 90 mol% of the MMPA goes to the two actives — the "up to
90%" of [2] — and all of the remaining 10% to DCMIT, which lumps the chloropropionamide and over-chlorinated
species that [2] lists separately. Chlorine is fed at the Cl₂/MMPA molar ratio of **2.9** of [2, example 2(ii)],
inside its preferred 2.0–3.2 window.

### Reaction and isolation

| Stream | kg per t concentrate | Basis |
| --- | ---: | --- |
| MMPA in | 136.56 | *calculated*, 1.14584 kmol at 90% selectivity |
| Chlorine in | 235.60 | *calculated*, 2.9 mol/mol MMPA [2] |
| Active out, in the washed cake | 143.50 | 107.5 CMIT + 36.0 MIT [5] |
| Hydrogen chloride out | 201.65 | *calculated*, 5.53115 kmol total |
| — of it bound in the cake as the HCl salt | 37.60 | **ASSUMED** 1 mol per mol of isothiazolone [2] |
| — of it free, stripped in the degasser | 164.06 | *calculated* by difference |
| Unreacted chlorine out | 5.92 | *calculated* as fed less consumed, 0.08347 kmol |
| DCMIT and related by-products out | 21.09 | *calculated* from the 10% selectivity loss |
| Process solvent | recirculating | make-up **OPEN** |

This part closes at **372.16 kg** in and out (*calculated*). Chlorine demand is **1.642 kg per kg of contained
active**, the dominant purchased input.

**Where the unreacted chlorine goes.** [2] sets its degassing target on the **chlorine dissolved in the solvent**
leaving the second reactor: below 1 mol, preferably below 0.1 mol, per mole of product. That is a limit on the
residue carried out with the liquid, not on the vent. At this feed ratio the *whole* unreacted inventory,
0.08347 kmol/t, is already under the preferred ceiling of 0.11458 kmol/t (*calculated* on 1.14584 kmol of
products), so the target is reachable without extra stripping — it is not a check on the vent load. The split of
those 5.92 kg between the air blast and the solvent is **ASSUMED** all-to-vent in the table above, which is the
conservative choice for sizing the scrubber; whatever stays dissolved returns with the recirculating solvent and
is consumed on the next pass or destroyed in the solvent regeneration [2].

### Acid treatment, bases and effluent

Routing all the acid into the product is impossible: neutralising all 5.53115 kmol in the concentrate would leave
263 kg/t of chloride salt against the 104.34 kg/t cap on non-active dry matter (*calculated*). The acid therefore
has to leave in two places, and both are closed here. **Selected case (ASSUMED)**: the free acid is stripped with
the excess chlorine and absorbed in a caustic scrubber, while the acid bound in the cake is released on
dissolution and neutralised with magnesium hydroxide, so the chloride it forms enters the product as part of the
magnesium stabiliser system that [3] describes.

| Sub-balance | In | Out |
| --- | --- | --- |
| In-product neutralisation: 2 HCl + Mg(OH)₂ → MgCl₂ + 2 H₂O | HCl 37.60, Mg(OH)₂ **30.07** | MgCl₂ **49.09**, water 18.58 |
| Vent scrubber: HCl + NaOH → NaCl + H₂O and Cl₂ + 2 NaOH → NaOCl + NaCl + H₂O | HCl 164.06, Cl₂ 5.92, NaOH **186.66** | NaCl **267.85**, NaOCl **6.21**, water 82.57 |

Each sub-balance closes exactly, at 67.67 kg and 356.63 kg on both sides (*calculated* before rounding; the
rounded scrubber inputs above add to 356.64). The whole boundary then closes as:

| Boundary flow | kg per t concentrate |
| --- | ---: |
| MMPA in | 136.56 |
| Chlorine in | 235.60 |
| Process water in | 738.83 |
| Magnesium nitrate stabiliser in | 50.00 |
| Magnesium hydroxide in | 30.07 |
| Sodium hydroxide in (scrubber) | 186.66 |
| **Total in** | **1,377.72** |
| Concentrate out (143.50 active + 49.09 MgCl₂ + 50.00 Mg(NO₃)₂ + 757.41 water) | 1,000.00 |
| Spent scrubber liquor out (267.85 NaCl + 6.21 NaOCl + 82.57 water) | 356.63 |
| By-product organics out, in the spent-solvent purge | 21.09 |
| **Total out** | **1,377.72** |

Of the 757.41 kg of water in the product, 18.58 kg is made by the neutralisation and 738.83 kg is added
(*calculated*). The scrubber liquor leaves as written at 75 wt% salt, which no scrubber runs at: diluting it to
an **ASSUMED** 10 wt% NaCl makes the aqueous discharge **2,678.5 kg/t of concentrate** and adds 2,321.9 kg/t of
dilution water that passes straight through (*calculated*; the table keeps the undiluted basis so the closure
stays exact). That liquor is the aqueous effluent of the process: it carries the hypochlorite the scrubber makes
from the chlorine, which has to be destroyed before discharge, and it goes to neutralisation and biological
treatment. Wash water, the solvent purge rate and any organic load carried into the effluent remain **OPEN**.

**Variants.**

- Recovering the free acid instead of scrubbing it gives **529.2 kg/t of 31 wt% hydrochloric acid** in place of
  the 186.66 kg/t of caustic and the 267.85 kg/t of salt. The chlorine vent still needs a small scrubber: 6.68 kg/t
  of NaOH for 4.88 kg/t of NaCl and the same 6.21 kg/t of hypochlorite (*calculated*).
- Sending *all* the acid to the caustic scrubber, so that no chloride enters the product, needs **227.91 kg/t of
  NaOH** and frees the whole 104.34 kg/t allowance for the stabiliser. That raises the salt load to **328.12 kg/t
  of NaCl** in 435.48 kg/t of liquor, 3,281.2 kg/t once diluted to the same 10 wt% (*calculated*; the sub-balance
  closes at 435.48 kg on both sides).
- Neutralising the bound acid with magnesium carbonate instead needs **43.47 kg/t** and releases **22.69 kg/t of
  CO₂** alongside the same 49.09 kg/t of MgCl₂ (*calculated*). Both registered labels note slow carbon dioxide
  evolution from the concentrate [5], which a carbonate base would explain; the brief does not treat that as
  evidence of the base actually used, which stays **OPEN**.
- On the disulfide substrate the same actives and the same 90% selectivity need **135.41 kg** of
  N,N'-dimethyl-3,3'-dithiodipropionamide and **189.06 kg** of chlorine and make **159.88 kg** of HCl per tonne of
  concentrate (*calculated* from C₈H₁₆N₂O₂S₂ + 3 Cl₂ → 2 MIT + 6 HCl, + 5 Cl₂ → 2 CMIT + 8 HCl and
  + 7 Cl₂ → 2 DCMIT + 10 HCl), that is 17.7% less chlorine and 20.7% less acid than the thiol route's
  stoichiometric 229.68 and 201.65 kg. No excess ratio is published for that variant, so it is stated at
  stoichiometry and is not comparable with the 235.60 kg fed above.

## Energy basis

[2] states the chlorination exotherm as about 1,000 kcal per kg of MMPA converted completely to CMIT, and
requires pre-cooled solvent and chlorine plus external cooling of both the solvent unit and the reactor to hold
25–35 °C. Applying that figure to the whole MMPA feed gives **571 MJ/t of concentrate** of reaction heat to
remove at low temperature (*calculated*; **ASSUMED** uniform for the MIT and by-product reactions, so an
approximation). At 20–35 °C this is a chilled-water or ice-water duty, not a cooling-tower duty. The two
neutralisations add their own, smaller exotherms, which are **OPEN**.

Everything else is **OPEN**: compression and metering of chlorine, agitation and pumping, the vacuum dryer when
the solid HCl salt is the sold form, the distillation or adsorption that regenerates the wash solvent, the vent
scrubber circulation, and refrigeration coefficient of performance. No electricity figure for this chemistry was
found in an open source.

## Library links

| Library entry | Connection |
| --- | --- |
| `chlor-alkali-1` | Chlorine, 235.60 kg/t concentrate, **and** the scrubber caustic, 186.66 kg/t — both products of the same plant. The largest library-supplied inputs by far. |
| `sodium-hypochlorite-1` | The scrubber makes 6.21 kg/t of hypochlorite in situ from the chlorine vent; the library process is the reference for handling and decomposition. |
| `hydrogen-chloride-1` | Reference point for the 164.06 kg/t of free acid if it is recovered as acid rather than scrubbed. |
| `methylamines-1` | Methylamine for the amidation that is understood to make MMPA, one step upstream of this boundary (route not verified here). |
| `acrylate-esters-1` | Methyl acrylate, the usual start of the 3-mercaptopropionate ester that is amidated to MMPA. Neither the ester nor the H₂S addition is in the library. |
| `glutaraldehyde-1`, `chlorine-dioxide-1`, `peracetic-acid-1`, `bromomethane-1`, `ortho-phenylphenol-1` | The other biocidal actives already covered. None is an isothiazolinone, which is why this class was selected. |
| [#1576 chlorinated isocyanurates](1576-chlorinated-isocyanurates.md), [#952 disinfectants](952-disinfectants.md) | The other biocide briefs: chlorine-release and quaternary ammonium products. |
| `chlorinated-residue-incineration-1`, `waste-incineration-1` | Sink for the spent chlorinated solvent purge and the 21.09 kg/t of chlorinated by-products. |
| `utility-chiller`, `utility-ice-water` | The 571 MJ/t of reaction heat is removed at 20–35 °C. |
| `utility-wwtp` and `lci/open/wastewater-treatment.yaml` → `wastewater-treatment` | The scrubber liquor, about 2.7 t/t after dilution, after dechlorination. |
| `chemicals/chemicals.yaml` → `chlorine`, `chlorobenzene`, `magnesium-nitrate`, `magnesium-chloride`, `sodium-chloride`, `sodium-hypochlorite`, `sodium-hydroxide`, `hydrogen-chloride`, `methylamine` | Already registered, so every inorganic stream of this balance has a slug. Magnesium hydroxide, CMIT, MIT, the reaction mass and MMPA are not, and would have to be added with a process. |
| `lci/open/` | **No proxy for an isothiazolinone or any other organic biocide.** The open background would resolve only the chlorine, caustic, solvent, incineration and wastewater lines; the active itself has no Tier-0 entry. |

## Open points

**Keep P3.** Before a process ID is reserved:

1. **Choose the substrate.** The disulfide is named as the industrial route [4]; the continuous thiol route has
   the published operating window and the better reported yield [2]. The decision changes chlorine demand by 18%
   and the acid load by 21%.
2. **Confirm the acid routing.** The split between stripped and bound acid, and so the choice between a caustic
   scrubber, acid recovery and magnesium neutralisation, is the biggest unresolved item in the balance. The
   caustic demand runs from 6.68 kg/t with full acid recovery, through 186.66 kg/t in the selected split-acid case,
   to 227.91 kg/t with all the acid scrubbed, and the salt in the effluent with it: **4.88, 267.85 and
   328.12 kg/t of NaCl** respectively. The same choice decides whether chloride or stabiliser fills the
   104.34 kg/t purity allowance.
3. **Break down the labelled 85.65%.** The registered specification [5] gives the actives and nothing else; the
   water, stabiliser and salt split used here is reconstructed, not sourced.
4. **Quality constraints as design constraints.** The 4,5-dichloro by-product and the nitrosamine precursors that
   the disulfide route generates are what both patents are about [2, 3]; they set the reactor hold-up, the
   degassing and the washing, so they belong in the design, not only in the product spec.
5. **Close the water and solvent balance.** Wash water, solvent make-up and purge, the dilution of the scrubber
   liquor and the organic load of the effluent are all unquantified here.
6. **Watch the approval date.** The EU approval expires 30 June 2027 [1]; renewal status and any change to the
   permitted uses decide whether this product is still the right representative when a process is built.
7. **Find deployment evidence.** No operating plant, capacity or route attribution could be confirmed from an
   open source, which is why the issue's deployment evidence stays unverified.

## Source register

1. Commission Implementing Regulation (EU) 2016/131 of 1 February 2016 approving C(M)IT/MIT (3:1) as an existing
   active substance for product-types 2, 4, 6, 11, 12 and 13, OJ L 28, 4.2.2016. Read from the
   [assimilated UK copy](https://www.legislation.gov.uk/eur/2016/131/data.htm?view=plain) because EUR-Lex refused
   automated access; legislation.gov.uk material is Open Government Licence v3.0, the EU original is reusable
   under Decision 2011/833/EU. Annex specification, approval dates and use conditions only, in our own words.
2. [US 5,315,008](https://patents.google.com/patent/US5315008A/en) (Bromine Compounds Ltd, granted 24 May 1994),
   "Process for the preparation of isothiazolone". Continuous chlorination of MMPA: reagent ratios, temperatures,
   hold-up times, the dissolved-chlorine degassing target, solvent choice, cake handling, by-product list and the
   reaction exotherm. Patent text, facts only.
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
5. US EPA Pesticide Product Label System, the registered specifications of two formulator concentrates:
   [Clear Control 14% M, EPA Reg. 69470-39](https://www3.epa.gov/pesticides/chem_search/ppls/069470-00039-20201207.pdf)
   (Clearon Corp., notification label of 7 December 2020) and
   [Kathon 886 MW Concentrate, EPA Reg. 707-129](https://www3.epa.gov/pesticides/chem_search/ppls/000707-00129-20001214.pdf)
   (label of 14 December 2000). EPA's label system is a US Government record of each registrant's own label; the
   ingredient statements, the formulator-only restriction and the corrosivity and gas-evolution notes are used as
   individual facts, in our own words, and no label text, layout or artwork is reproduced.

Both patent full texts were read from the public PDF of the patent office record. Leads left unopened: the
French competent authority's BPR assessment report and the ECHA Biocidal Products Committee opinions behind [1],
which would give the technical-concentrate composition, and the EU Union authorisations of CMIT/MIT product
families, which would give authorised product concentrations. No licensed inventory, encyclopedia or commercial
database value was used. All calculations and prose are original; no third-party table, figure or passage is
reproduced.
