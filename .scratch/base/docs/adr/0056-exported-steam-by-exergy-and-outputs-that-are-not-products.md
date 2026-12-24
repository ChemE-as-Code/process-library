# 0056. Exported steam is allocated by exergy; an output that is not a product is released, internal or recovered

- **Status:** Proposed, 2026-12-13
- **Amended 2026-12-17** (#1893): core ADR 0105 (in the pinned core) adopted the mean-temperature
  fix the Decision proposes: exported steam with a pressure is priced at the Carnot factor of
  Tm = dh/ds of raising it from feed water, the utility's `return_temperature` or else 105 C
  (ASSUMED in core). The steam shares under Applied and the CO2 figures under Consequences are
  those of 2026-12-13; the current values are in each entry's lca/results.md. For ethylene-1 the
  steam share is now 8.1 % and the fossil CO2 0.3998 kg per kg of ethylene, with its 115 C BFW as
  `return_temperature` (its DESIGN D-021).
- **Deciders:** the owner, as the library's maintainer (drafted by an agent session for #309)
- **Scope:** the LCI pipeline: `scripts/build_lci.py` (two exchange-override kinds, emission
  proxies), `schemas/lci-mappings.schema.json`, the shared vocabulary `lci/mappings.yaml`
  (`allocation:`, `proxies:`), the per-process overrides `processes/<id>/lca/mappings.yaml`, and
  the studies of the processes named below. It applies the co-product rule of
  [docs/system-model.md](../system-model.md) section 2, the direction rule of
  [ADR 0042](0042-an-output-never-links-to-a-supply.md) and the route rule of
  [ADR 0054](0054-wastes-link-by-their-route-to-treatment-or-recovery.md).

## Context

After ADR 0054 sixteen mapping gaps of the default build (#309) were outputs that are neither a
waste to treat nor a product of the Atlas, and a few inputs that are not purchases:

1. **Exported steam** of four plants (ethylene-1, mto-olefins-1 and acrylonitrile-1 HP steam,
   formaldehyde-1 MP steam). The system model says exported steam is a co-product, allocated by
   energy or exergy and never credited; ADR 0042 forbids linking it to a steam supply (it would be
   booked as bought in). The studies left it outside their allocation, so the steam left without
   a burden and the build reported a gap. Energy content would weigh a kWh of steam at 200 to
   520 C like a kWh of chemical energy: it would give ethylene-1's steam 16 % of the burdens,
   acrylonitrile-1's 33 %, formaldehyde-1's 21 %.
2. **Inerting nitrogen vented unchanged**, booked by core as the disposal of a consumable
   (`disposal:consumable.nitrogen` in acetylsalicylic-acid-1, polyamide-66-1, polypropylene-1,
   potassium-tert-butoxide-1). ADR 0054 asked core to write it as released; until then the build
   has no way to say "returned to the air".
3. **Vents and off-gases that are emissions** (4-aminophenol-1's hydrogen vent,
   monoclonal-antibody-1's culture off-gas with biogenic CO2), declared as `missing` outputs in
   the studies.
4. **Flows inside one plant** whose burden the dataset already counts: cyanocobalamin-1's spare
   heat of its own biogas boiler (the boiler's flue gas is in the dataset's emissions).
   (iodomethane-1's vent to its own adsorber was first taken as one; review found its
   iodomethane, loaded on the carbon, counted nowhere, so it goes to incineration with the carbon,
   `incineration-c15`, 8.5 wt% carbon.)
5. **A combustion booked as a technosphere exchange**: cyanocobalamin-1's surplus biogas, flared
   or fired for heat, whose CO2, methane slip and N2O no background activity holds.
6. **A by-product sold for use**: aluminium-1's bath withdrawn (excess bath sold, spent pot lining
   re-used in cement or rock wool by its first route).

Options considered for (1): energy allocation (the system model allows it, but it overweights
heat); a substitution credit (not in the cut-off model); exergy (this decision). For (2) and (4):
a cut-off exclusion (wrong: they are neither recycling nor energy recovery), a core change (a
release form for a consumable's disposal; out of scope for a library change, proposed below), or
an override kind in the build (this decision).

## Decision

- **Exported steam is allocated by exergy, in the study and in the database.** The study
  (`lca/lca.yaml`) lists the steam in `allocation.coproducts` with `method: exergy`; core writes
  it as a product and computes its exergy per kWh from its carrier (Carnot factor,
  T0 = 298.15 K). For saturated steam this is close to the real exergy of the heat taken up from
  boiler feed water (within 3 to 7 %); for superheated steam it is an upper bound, since most of
  that heat goes in well below the supply temperature: ethylene-1's SHP steam (115 bar, 520 C) by
  IAPWS-97 has about 0.47 kWh of exergy per kWh against a Carnot factor of 0.62, so its steam
  share is about 8 % rather than the 10.3 % stated. The fix is core's: the Carnot factor of the
  mean thermodynamic temperature (dh/ds) of the heating, not of the supply temperature (proposed
  to core). The internal override refuses a `counted_by` exchange of amount 0, a free one, or one
  that is itself internal or released unchanged; a `pass_through` without a stated composition
  applies only to a consumable's own disposal (`disposal:consumable.*`) (amended after review). Each material product's standard chemical exergy (kJ/kg) is stated in
  `allocation.properties` with its source: computed from the stream composition, the ideal-gas
  formation enthalpy and absolute entropy of each component (the `chemicals` package 1.5.2) with
  the element exergies of Szargut, Morris and Steward (1988, reference environment model II,
  298.15 K), gas-phase basis, mixing terms neglected (water in an aqueous product as liquid).
  `lci/mappings.yaml` `allocation:` holds the same method with `rule: physical-exergy`, so the
  database follows the study. No `allocation.deviation` is needed: this is the library's rule.
- **Exported steam has no `inventory_key`.** With one, the steam row of process.yaml would give
  the product the registry slug `steam`, and `prefer_atlas` would link other plants' steam
  inputs to it as a supplier (mto-olefins-1 did so for 253 links). The export stays a co-product
  of its plant only.
- **`pass_through: <component>`** (exchange override): an output released unchanged as a
  substance of `lci/mappings.yaml` `pass_through:` is not exported, and the activity comment gives
  that entry's decision. The build refuses it on an input, on a component without an entry, and
  on an exchange whose stated composition has another component.
- **`internal: {counted_by: [...]}`** (exchange override): an input or output between two parts of
  the same plant is not exported when the exchanges named in `counted_by`, which must be in the
  same dataset and may not be the exchange itself, count its burden. The activity comment names
  them.
- **Emission proxies.** A proxy of `proxies:` may state `emissions:` (biosphere3 UUID, name,
  categories, unit, amount per unit, source) with or without inputs; the build exports them as
  biosphere exchanges of the proxy's activity, in both backgrounds. An estimate proxy (`basis`,
  ADR 0039) may not have emissions. Amounts come from the study's own stoichiometry and open
  single factors (IPCC 2006), never from a licensed database.
- **Vents and off-gases that are emissions are fixed in the study**, not in the build: the output
  is `emission: true` and its components are elementary flows (`emission:<id>` with a
  compartment and, for biogenic carbon, `origin: biogenic`); nitrogen and oxygen of air are free;
  components the stream template lists at 0 kg are declared zeros.
- **A by-product sold for use** goes to `material-recovery` by its first route (ADR 0054).
- Applied (blocks headed "Wave 8B" in the files):
  - ethylene-1 D-020, mto-olefins-1 D-012, acrylonitrile-1 D-011, formaldehyde-1 D-012: exergy
    shares of the steam 10.3 %, 0.9 %, 17.2 % and 7.5 %;
  - the four nitrogen purges: `pass_through: N2`;
  - 4-aminophenol-1: the vent's hydrogen to air (no GWP100 in IPCC AR6, so no climate burden);
    monoclonal-antibody-1: the off-gas CO2 as biogenic, 2.10 kg per kg of antibody;
  - cyanocobalamin-1: the boiler's spare heat `internal` (counted by its flue-gas emissions); the
    surplus biogas fired or flared links to the emission proxies
    `cyanocobalamin-surplus-biogas-heat` and `-flared` (biogenic CO2, the fossil share of the
    gas's carbon as fossil CO2, the methane left unburnt as the study assumes it, 2 % in the flare
    and 1 % in the boiler, N2O by IPCC 2006 Vol. 2 Table 2.3); no heat credited;
  - iodomethane-1: the vent to its adsorber, whose iodomethane is incinerated with the spent
    carbon: `incineration-c15` (the carbon's disposal counts the fresh carbon only);
  - aluminium-1: the bath withdrawn to `material-recovery`; the landfilled share of the spent pot
    lining is not counted (a lower bound).

## Consequences

- 15 of the 85 mapping gaps close in the default build (85 to 70); the open profile keeps 0
  exchanges without an open target. Two stay open on purpose: e-methane-1's hydrogen feed (no
  water-electrolysis process in the library yet, the producer to link) and lime-1's refractory
  lining (no sourced amount; an unsourced placeholder zero stays a gap by design).
- The steam plants' burdens per kg of their main product fall by the steam's share (ethylene-1's
  fossil CO2 from 0.433 to 0.390 kg/kg with mass allocation before; acrylonitrile-1's allocated
  CO2 from 0.43 to 0.36 kg/kg). Benchmarks on an unallocated basis are unchanged.
- Exergy allocation needs a chemical exergy per product. The computation is a screening one
  (gas-phase basis, mixing and condensation terms neglected, about 1 %), checked by a test
  (`tests/test_coproduct_exergy.py`) against the compositions in the datasets. Core could compute
  it from the components' formation data, as it does the steam's (proposed below).
- `pass_through` and `internal` are curation: a reviewer checks that the substance really leaves
  unchanged and that the named exchanges really count the burden. The build checks only what it
  can (component, direction, composition, presence of the exchanges).
- Proposed core changes (not made here): write an inerting gas's disposal as released (elementary,
  pass-through) when the consumable leaves to air unchanged, as ADR 0054 asked; compute a material
  product's standard chemical exergy from its composition for `allocation: exergy` when the study
  gives none.
- New ADR numbers drafted in parallel may collide with this one; renumber on merge.

## Evidence

- `scripts/build_lci.py`: `Linker.released_unchanged`, `Linker.internal`, the emission-proxy
  export in `build_activities`, the check in `load_mappings`;
  `schemas/lci-mappings.schema.json` (`exchange_override.pass_through`, `.internal`,
  `proxy.emissions`).
- `lci/mappings.yaml`: `allocation:` of the four steam plants, the proxies and technosphere
  entries `cyanocobalamin-surplus-biogas-flared` and `-heat`.
- The studies and DESIGN.md of the four steam plants, 4-aminophenol-1 and monoclonal-antibody-1
  (regenerated with the pinned core); the overrides of the processes named above.
- Tests: `tests/test_lci_released_and_internal.py`, `tests/test_coproduct_exergy.py`,
  `tests/test_acrylonitrile_1.py` (its allocation test, which encoded the mass allocation).
- `scripts/build_lci.py --strict`: mapping gaps 85 before, 70 after; `--background open`: 0
  exchanges without an open target.
