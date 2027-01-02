---
stage: design-brief/v1
issue: 1081
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: out-of-taxonomy
family_note: vapour recovery
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1081-organic-vapor-membranes.md
    issue: 1081
    author: codex
  sha256: 1b98cd0bea05cfc9727feb84663e9d23ba0395597f5c2d1b62248f3644aa99e1
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Service and battery limits counts 1 t of recovered liquid C3 and fixes the unit at 6,000
          lb/h of wet bin gas, calculated to yield 501 kg/h of liquid.
      feeds:
        state: present
        evidence: External component balance gives the bin gas as 14.0% propylene, 0.3% propane, 84.4%
          nitrogen, 1.0% hydrogen and 0.3% water by volume, at an assumed 298 K and 1.1 bar absolute.
      product_grade_state:
        state: present
        evidence: Service and battery limits defines liquid C3 to the splitter at a calculated 97.8 wt%
          propylene on a hydrocarbon basis, with no polymer-grade credit.
      route:
        state: present
        evidence: Compression to about 200 psia, molecular-sieve drying, condensation at about -25 °C
          and two membrane steps with first-permeate recycle are selected. Condensation alone and PSA
          are discussed as alternatives.
      boundary:
        state: present
        evidence: Service and battery limits includes compression, drying, refrigeration, membranes and
          liquid pumping. The bin, polymerisation, splitter and flare combustion are outside.
      assumptions:
        state: present
        evidence: Marked assumptions include ideal gas, equal C3 recoveries, gas-free liquid, pure nitrogen
          return, 14 and 1.1 bar absolute membrane pressures, constant selectivity 29.2, 0.70 compression
          efficiency and refrigeration COP 2.
      comparison:
        state: present
        evidence: Electrical screen compares 389 kW at 45% recycle with the 630 kW reported in [A, Table
          IV]. External component balance sets 501 kg/h of liquid against the vendor's 454 kg/h.
      target:
        state: present
        evidence: Open points and recommended next step calls for a simultaneous plant survey and then
          closed C3 and nitrogen balances against the vendor totals, before permeance tests and area selection.
    consistency:
      confirmed: true
      evidence: Recomputed inlet, liquid, return and flare flows, 97.8 wt%, 18.2 mol% saturated overhead,
        the backward cross-flow integration (41.25 kmol/h recycle, 45.0%, 50.4 mol% C3), 389 and 339 kW,
        777 and 677 kWh/t and the 8.5 mol% polypropylene-1 vent. All agree, as do D-007 and D-008 there.
        The mismatch between percentage recoveries and vendor pounds per hour is disclosed.
    sources:
      confirmed: false
      evidence: 'A pp. 8-9 confirms three operating units, the flowsheet and all Table IV figures. B confirms
        1,000 lb/h and the 10 to 1 bar case, but its Table 1 (p. 14) lists 5,000 lb/h for the same assay,
        recoveries and product rates, which the brief omits. C, E and F support their claims. D is unreachable:
        robots rules exclude both the article and the HERO abstract, so 34.4 GPU and selectivity 29.2
        are unconfirmed.'
    open:
    - 'Source D (PU-PVDF abstract) was not readable because robots rules exclude the journal page and
      the HERO record. It carries the 34.4 GPU permeance and the selectivity of 29.2 that sets the 45%
      recycle and 389 kW estimate. Needed: the abstract read by a person, or an openly readable selectivity
      source, or the value relabelled ASSUMED.'
    - 'Sources A and B conflict on the feed rate behind the basis. A Table IV gives 6,000 lb/h; B Table
      1 gives 5,000 lb/h with the same assay, recoveries and product rates. By calculation 5,000 lb/h
      gives 920 lb/h C3 and 1,988 lb/h nitrogen, close to the reported 1,000 and 2,000, while 6,000 gives
      1,105 and 2,386. Needed: choose the feed rate with reasons and restate the basis and power comparison.'
    deferred:
    - Module area, mixed-gas permeance at the real overhead composition, fouling and module life need
      test data.
    - Metering scope of the 630 kW, dryer regeneration load and refrigeration performance belong to utility
      design.
    - Flare permit limits, oxygen trips and relief routing follow in site hazard review.
---
# Organic vapor recovery by membranes from polypropylene purge gas

[Candidate #1081](https://github.com/ChemE-as-Code/process-library/issues/1081) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P2 ·
**Unreviewed. Calculation maturity is not assessed.**

Select polypropylene (PP) resin degassing because the nitrogen sweep carries a
recoverable propylene load and both components have a destination on site.
Jacobs et al. [A, p. 8] report three operating PP recovery units at publication.
Baker [B, p. 13, Figure 7 caption] documents an installed PP plant unit recovering
about 1,000 lb/h of hydrocarbons. Site name and independent verification remain **OPEN**.
Use their performance example as a design basis only.

## Service and battery limits

Count **1 t of recovered liquid C3** delivered to the propylene/propane splitter.
The screening grade is *calculated* at 97.8 wt% propylene on a hydrocarbon basis
from the equal component recoveries below. Dissolved gases and splitter acceptance
are OPEN. No polymer-grade credit is taken.

Use 6,000 lb/h of wet bin gas [A, p. 9, Table IV] at **ASSUMED** 298 K and
1.1 bar absolute. The balance below gives the inlet assay. Follow [A, pp. 8–9,
Fig. 7] with nitrogen return as in [B, p. 12].

1. Mix fresh vent and first permeate at compressor suction. Compress to about
   200 psia, dry over molecular sieve and refrigerate to about −25 °C.
2. Separate liquid, recover cold from both phases and pump liquid to the splitter.
   Feed rewarmed overhead to the first membrane. Its C3-rich permeate recirculates
   for another pass through the condenser.
3. Polish the nitrogen-rich residue in a second membrane. Return final high-pressure
   residue to the bin after pressure control. Use second permeate for dryer
   regeneration and route wet exhaust to flare.

Include refrigeration, aftercooling and liquid pumping. No vacuum pump is assumed.
Import electricity, cooling water, modules and sieve replacements. Exclude the
bin, polymerization, splitter and flare combustion.

**Alternatives.** Condensation alone recovers essentially no C3 from the
fresh dry gas at these conditions (see dew-point check below). Lowering temperature further increases refrigeration
lift. The membrane recycles enriched vapor so the condenser sees a higher organic
partial pressure. Alternatively, pressure swing adsorption after condensation
can return desorbed hydrocarbons to compression and deliver nitrogen from the beds
[C, description of PSA system 57]. For this wet feed, compare cyclic working
capacity after drying and recompression of blowdown against membrane recycle
power. No matched energy ranking is available.

## Membrane evidence

At ambient temperature with 28% propylene in nitrogen, a PU–PVDF composite
gave 34.4 GPU propylene permeance and propylene/nitrogen selectivity 29.2
[D, p. 371, abstract]. These are mixed-gas measurements. Test pressures are
OPEN in the abstract. Neither module identity nor performance at the leaner
separator outlet is established. Baker's illustrative 10% hydrocarbon in nitrogen
case [B, p. 9] uses 10 bar feed and 1 bar permeate (*calculated* ratio 10).
For this screen **ASSUME** both stages operate at 14 bar absolute (rounded
compressor discharge, negligible losses) against 1.1 bar absolute, giving
*calculated* ratio 12.7. Module area remains OPEN.

## External component balance

Inlet volume percentages and overall 91% hydrocarbon and 50% nitrogen
recoveries come from [A, Table IV]. **ASSUME** ideal gas, rounded molar masses
in the table, 0.453592 kg/lb, equal C3 recoveries, gas-free liquid, pure nitrogen
return and all remaining material in the wet flare header over a dryer cycle.
The pure return approximates the reported 99 vol% nitrogen. All flows are
*calculated* in kmol/h. For each species multiply its mole fraction by
6,000 × 0.453592 divided by the mole-fraction weighted mean molar mass.
Subtract liquid and return from inlet before rounding.

| Species | Feed vol% | kg/kmol | Inlet | Liquid | Return | Wet flare |
|---|---:|---:|---:|---:|---:|---:|
| Propylene | 14.0 | 42 | 12.821 | 11.667 | 0 | 1.154 |
| Propane | 0.3 | 44 | 0.275 | 0.250 | 0 | 0.025 |
| Nitrogen | 84.4 | 28 | 77.293 | 0 | 38.646 | 38.646 |
| Hydrogen | 1.0 | 2 | 0.916 | 0 | 0 | 0.916 |
| Water | 0.3 | 18 | 0.275 | 0 | 0 | 0.275 |

*Calculated* by summing component mass flows, liquid is 501 kg/h and returned
nitrogen is 1,082 kg/h. Table IV also gives 1,000 and 2,000 lb/h respectively
(*calculated* 454 and 907 kg/h). Keep the percentage basis pending reconciliation.
Residual C3 is *calculated* as 501 × 0.09/0.91 = 49.5 kg/h or about 2.9 mol%
of wet exhaust. At the reported purity, *calculated* return impurities could
total 38.646 × (1/0.99 − 1) = 0.390 kmol/h. Their identity, actual vent split
and any water knockout are OPEN. This is upstream of destruction. Applicable
air limit and compliance are OPEN pending jurisdiction, permit, flare performance
and measured releases.

## Dew point and first-stage recycle

**ASSUME** all C3 behaves as propylene with saturation pressure 2.55 bar at
−25 °C and the other dry gases behave as nitrogen. With ideal vapor and pure
C3 liquid, saturated overhead at 14 bar has C3 mole fraction 2.55/14 = 0.182.
Fresh dry gas has only 14.3/99.7 = 14.3 mol% C3 (partial pressure 2.01 bar).
The ideal model predicts no liquid until membrane recycle enriches the feed.

The first-stage residue feeding the polishing stage contains the dry external
outputs other than liquid, totaling 79.388 kmol/h including 1.179 kmol/h C3.
For recycle R in kmol/h, saturated overhead therefore requires mean permeate
C3 fraction [0.18214 × (79.388 + R) − 1.179]/R. At 25% of wet fresh flow
(R = 22.895 kmol/h), that requires 76.2 mol% C3.

For a binary cross-flow estimate, **ASSUME** constant selectivity 29.2 [D],
constant pressures and local permeate removal without mixing along the module.
For local retentate flow F and C3 fraction x, solve the flux ratio for physical
permeate fraction y using pressure ratio r = 14/1.1.

    y/(1 − y) = 29.2 × (x − y/r) / [(1 − x) − (1 − y)/r]
    d(Fx)/dF = y

Integrate backward from F = 79.388 and Fx = 1.179 kmol/h, adding y × ΔF
to Fx per ΔF = 0.0001 kmol/h until x reaches 2.55/14. The *calculated*
overhead is 120.63 kmol/h, giving R = 41.24 kmol/h (**45.0%** of wet fresh
flow) and mean permeate 50.4 mol% C3. This closes the lumped C3 balance
conditional on the assumed external recoveries.

## Electrical screen

**ASSUME** isothermal compression at 0.70 equivalent electrical efficiency,
25 °C aftercooling, mean heat capacity 32 kJ/(kmol K), latent heat 400 kJ/kg
and refrigeration COP 2. Neglect dryer mass removal and cold recovery for duty.
For suction flow S = 91.58 + R in kmol/h, calculate electrical loads in kW.

    Compressor = S × 8.314 × 298 × ln(14/1.1)/(3600 × 0.70)
    Refrigeration = (S × 32 × 50 + 501 × 400)/(3600 × 2)

| Recycle case | Compressor kW | Refrigeration kW | Sum kW | kWh/t liquid |
|---|---:|---:|---:|---:|
| 45% cross-flow estimate | 332 | 57 | 389 | 777 |
| 25% non-closing lower bound | 286 | 53 | 339 | 677 |

Divide by 0.501 t/h before auxiliaries. Use 389.44 kW at 45% recycle for
intensity and retain the original rounded 339 kW for the lower bound. Table IV [A]
reports **630 kW** without specifying electrical scope. Its refrigeration
footnote applies to capital cost. Vendor power exceeds the original 339 kW
screen by 291 kW (about 1.9 times the screen) and the revised estimate by
241 kW (about 1.6 times). Reconcile metering boundaries, recycle, compression
path, dryer regeneration and refrigeration performance before sizing.

## Integration and hazards

In committed `processes/polypropylene-1/DESIGN.md`, D-007 sends a liquid
propane purge to a splitter. D-008 sends the combined steamer and dryer vent
to oxidation with 35 kg water vapor, 20 kg nitrogen and 2.8 kg C3 per tonne
PP. This is a potential source only after bulk water removal and recharacterization.
At those rounded loads the dry C3 fraction is *calculated* as
(2.8/42)/(2.8/42 + 20/28) = 8.5 mol% assuming all propylene. Retain the
existing oxidizer disposition until a replacement balance is available.

- **#858 gasoline blending** would supply a different, air-bearing terminal vapor.
  Keep recovered C3 out of the gasoline pool without blend qualification.
- **#1034 hydrogen PSA** has no assumed connection. Dilute hydrogen follows
  the purge here and earns no hydrogen product credit.
- **#1646 on-site nitrogen** supplies bin makeup after confirming return purity,
  oxygen and pressure. Credit only displaced makeup.

NOAA [E, Physical Properties] lists propylene's flammable range in air as
2–11.1 vol%. Neither the inert feed nor the mixed flare gas can be classified
from that binary range alone. Air entering suction during shutdown or loss
of blanketing can create a flammable mixture. Maintain positive inert pressure,
monitor oxygen and verify purge completion before admitting hydrocarbons
[F, inerting guidance]. Mixture-specific oxygen trips and relief routing need
site hazard review.

## Source register

Accessed 2026-12-29 in relevant parts. A, B and D are copyrighted publications
with no open republication licence assumed. C is a public patent disclosure.
Use isolated technical facts only from A–D under the repository facts policy.
Balance inputs are published engineering facts from A and explicit assumptions.
E is a federal reference with attributed third-party data, used for facts only.
F is UK Crown guidance under Open Government Licence v3.0 except where indicated.

- A. Jacobs, Gottschlich and Buehner, [DeWitt polyolefin recovery paper](https://www.mtrinc.com/wp-content/uploads/2018/08/dewitt.pdf), pp. 8–9.
- B. Baker, [Vapor/gas separation](https://www.mtrinc.com/wp-content/uploads/2018/09/MT01-Fane-Memb-for-VaporGas_Sep-2006-Book-Ch.pdf), pp. 9 and 12–13.
- C. [US 6576043 B2](https://patents.google.com/patent/US6576043B2/en), description of streams 59 and 3.
- D. [PU–PVDF thin film composites](https://www.sciencedirect.com/science/article/abs/pii/S037673880800584X), Journal of Membrane Science 323, [indexed abstract](https://hero.epa.gov/reference/4433965/) only.
- E. [NOAA CAMEO propylene](https://cameochemicals.noaa.gov/chemical/4355), explosive limits.
- F. [HSE inerting](https://www.hse.gov.uk/comah/sragtech/techmeasinerting.htm), air ingress and monitoring.

Not read for evidence here: Ullmann's *Membranes: Separation of Organic Vapors
from Gas Streams*, the full PU–PVDF paper, Baker and Jacobs' earlier degassing
article, EU Decision 2022/2427 and operator records.

## Open points and recommended next step

Obtain a simultaneous plant survey covering bin inlet and outlet, separator
phases, both membrane sides, dryer exhaust and metered drives across a regeneration
cycle. Close C3 and nitrogen against the competing vendor totals first. Then test
mixed-gas permeance, fouling and module life on the measured overhead before
choosing membrane area or comparing bids with PSA.
