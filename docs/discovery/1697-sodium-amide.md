# Sodium amide

Sourcing brief for [#1697](https://github.com/ChemE-as-Code/process-library/issues/1697)
under #306 and #174. No process ID reserved. Calculation maturity and review
are both **not assessed**. The proposed boundary awaits review.

## Route choice

- **Reference — molten sodium with independent ammonia supply.** Bubble dry,
  air-free NH3 through molten Na and pass ammonia-bearing gas onward through
  a series of sodium charges. DE2638223A1 (description, series arrangement
  and gas distributor) supports this configuration. It allows a standalone
  reagent plant to operate independently of downstream production. The
  cascade and final ammonia recovery are separate operations.
- **Indigo integration.** DE2638223A1 (description, Heumann–Pfleger indoxyl
  melt and gas return) connects the ring-closure exhaust to the sodium
  reactor. Its ammonia displaces fresh feed, but incoming hydrogen adds to
  the vent load. Dust, other contaminants and the timing of gas availability
  would need measurements from the host plant (#1042).
- **Liquid ammonia.** GB1407120A (abstract) describes pressurised liquid
  ammonia with an alkali azide catalyst. This alternative needs a solvent
  recovery balance and evidence on catalyst fate, product purity and
  pressure containment before comparison on a packed-product basis.

## Patent evidence

DE2638223A1 describes bath temperatures of about 300–450 °C (preferably
350–400 °C) and NH3 line overpressure of 0.01–1.0 atm or more (preferably
0.1–0.5 atm). In the patent example, a 100 kg Na charge in a 0.3 m³ reactor
at 340–370 °C and 0.25 atm gauge reacted completely after 4 h. The reported
yield was 97%, with at most 0.05% alkali hydroxide in the product. These
patent figures lack independent plant confirmation.

## Supply-chain value

The repository's `coverage.yaml` has no sodium amide entry. Sodium metal
(#1241) is upstream. Use `ammonia-1` as the prospective fresh ammonia supplier.

The classical Wislicenus route consumes sodium amide and nitrous oxide.
However, `processes/sodium-azide-1/DESIGN.md` (SRC-3 and D-001, closed issue
#167) rejects that route and selects hydrazine and methyl nitrite. **The gap
is coverage of the classical route.** The current entry has no amide feed,
background link or proxy to replace. A sodium amide entry would supply the
upstream inventory for a future classical variant. That variant would still
need its own conversion and separation model.

## Proposed gate and operations

Count one tonne of NaNH2 content in solid product packed under dry nitrogen.
Grade, residual sodium limit, package size, annual capacity and geography
remain open. Molten transfer to a captive user would move the gate before
solidification and packing.

Include receipt and melting of solid sodium metal, vaporisation and drying
of refrigerated anhydrous ammonia, dry gaseous N2 for blanketing, the
cascade, melt withdrawal, cooling and packing. Exclude manufacture of all
three feeds and downstream use.

Include off-gas scrubbing, ammonia regeneration and drying. Recovered NH3
leaves the scrubber train as an **internal recycle** to the cascade.
Hydrogen-rich gas leaves at the site flare header after ammonia removal.
Collection and conditioning are inside, final combustion and its emissions
outside. Assign no hydrogen export credit. Track scrubber purge, spent
drying media and off-spec solids separately.

## Per-tonne material check

`Na + NH3 → NaNH2 + ½ H2`

Using CIAAW atomic weights rounded to Na 22.990, N 14.007 and H 1.008,
the basis is 1,000 / 39.013 = 25.63 kmol NaNH2. **ASSUMED** complete
sodium conversion and selectivity, pure reactants, no packing loss and no
catalyst. The theoretical inputs are 589.29 kg Na and 436.55 kg NH3.
Hydrogen co-production is 25.84 kg.

DE2638223A1 reports NH3 consumption in earlier industrial practice of
10–100% or more above stoichiometric demand. Use the lower, most favourable
end (10%) as the **ASSUMED** cascade inlet excess with **ASSUMED** 95%
net recovery of unused ammonia to illustrate the split.
All figures below are kg per tonne of active product.

| Stream | Calculation | kg |
| --- | --- | ---: |
| Gross NH3 to cascade | 1.10 × stoichiometric demand | 480.20 |
| NH3 in raw off-gas | 0.10 × demand | 43.65 |
| Dry NH3 returned | 0.95 × unused NH3 | 41.47 |
| Unrecovered NH3 | 0.05 × unused NH3 | 2.18 |
| Fresh NH3 | demand plus loss | 438.73 |

Reactive mass closes at 1,028.02 kg on each side including loss. The
partition of that loss between purge and gas is unknown. Nitrogen flow
and packaging are unquantified.

At 100% excess, the same 95% recovery splits about 437 kg/t of unused
NH3 into 415 kg/t recycled and 22 kg/t lost.

## Reaction heat

At 298 K, standard formation enthalpies from `chemicals` 1.5.2 give
ΔᵣH° ≈ −123.8 − (−45.6) = −78.2 kJ/mol for solid NaNH2 from solid Na
and gaseous NH3. Na and H2 in their standard states contribute zero.
At 25.63 kmol/t this releases about 2.0 GJ/t NaNH2. This reference value
does not establish the duty at bath conditions. The exothermic cascade
needs heat removal as well as start-up and melting heat.

## Hazards and open questions

Princeton EHS identifies violent water reaction and shock-sensitive
oxidation products on ageing in air. Review moisture isolation between
any wet recovery equipment and sodium, inert containment through packing,
stock age controls and disposal of suspect material. Hydrogen can form
flammable mixtures with air (DOE). Review air ingress, ignition, vent
capacity and residual ammonia exposure before accepting the outlet.

The next deliverable after brief review is a **block flow diagram** with
a separate gas balance. The patent excess range and theoretical hydrogen
yield are checks only. Plant-scale yield and energy use
still need verification.

- How do plant bath temperatures, NH3 line pressures and batch times
  compare with the patent? What stage residence times and conversions,
  feed impurity limits, decomposition limits and side reactions apply?
  Which materials tolerate the melt?
- Can the ammonia vaporiser and absorber concepts in `ammonia-cracking-1`
  and `ammonium-hydroxide-1` be adapted? Verify NH3–H2 equilibrium and,
  for water washing, NH3–water equilibrium and dehydration performance.
- What measured recovery, purge, bath heating, cooling, regeneration steam,
  compression power and flare fuel demands apply per tonne?

## Source register and reuse

- [DE2638223A1](https://patents.google.com/patent/DE2638223A1/en),
  open patent, description passages identified above read in German and
  machine translation. Evidence of configurations, no performance guarantee.
- [GB1407120A](https://patents.google.com/patent/GB1407120A/en),
  public abstract read only, liquid-phase catalyst and pressure regime.
- [CIAAW abridged atomic weights](https://www.ciaaw.org/abridged-atomic-weights.htm),
  H, N and Na rows consulted for the calculation.
- [chemicals 1.5.2](https://pypi.org/project/chemicals/1.5.2/),
  standard formation enthalpies from `chemicals.reaction` using the CRC
  table for solid NaNH2 (`Hfs`, 7782-92-5) and ATcT for gaseous NH3
  (`Hfg`, 7664-41-7).
- [Princeton EHS, Sodium Amide](https://ehs.princeton.edu/laboratory-research/chemical-safety/chemical-specific-protocols/sodium-amide),
  opening hazard summary read. [US DOE, Is hydrogen safe?](https://www.energy.gov/cmei/fuels/hydrogen-safe),
  flammability discussion read. Both support hazard screening only.
- [Ullmann’s Encyclopedia of Industrial Chemistry, Sodium Amide](https://doi.org/10.1002/14356007.a24_267),
  original edition per #1697, §2 pp. 263–267, §3 pp. 268–269, §4 p. 269,
  §5 pp. 269–271 and §6 pp. 271–272. Issue author reports reading these
  sections. Citation only here, chapter and pagination not independently
  checked.

Original scope notes and calculations only. Public access does not confer
reuse rights. Facts are restated with attribution. No third-party text,
figures or tables are reproduced.
