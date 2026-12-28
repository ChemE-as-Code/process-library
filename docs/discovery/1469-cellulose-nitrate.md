# Cellulose nitrate for coatings

Sourcing brief for [#1469](https://github.com/ChemE-as-Code/process-library/issues/1469).
No process ID reserved. Calculation maturity and review are **not assessed**.
Only industrial lacquer and coating grades are in scope. Propellant and explosive
grades are out of scope.

## Route decision and overlap

Use mixed nitric and sulfuric acid nitration as the reference. The discovery
record [U] identifies it as the dominant route, with both batch and continuous
operation. Both need an acid recovery balance. Batch inventories would need
averaging over complete cycles for comparison with continuous flows. The minor
sulfate-free alternative uses nitric acid and magnesium nitrate and recycles
the salt solution [U]. It would need separate evidence for salt losses and
water removal. Magnesium nitrate rectification in `nitric-acid-concentrated-1`
is an analogue for the salt loop only. Keep the sulfate-free variant outside
the reference inventory.

Neither `coverage.yaml` nor `REFERENCE.md` lists cellulose nitrate under either
name. On the issue descriptions supplied with #1469, #899 groups cellulose
esters, #731 concerns acetate, #898 concerns the cellulose feed and closed
#119 concerns nitric acid. Keep #306 and #174 as trackers. No child is proposed.

## Gate and grade

Count one tonne of wetted fibrous product at dispatch. **ASSUMED** reference
case for comparison in the EU, with annual capacity and site unknown.
Select Synthesia E 24 with nominal 30 mass % ethanol. Synthesia specifies
350–450 mPa·s for a 24% solution of cellulose nitrate in 95% acetone.
The 30% grade allows 28–32% wetting agent and at most 5% water. Moisture
must remain at or above 25% during transport and storage [S].

**ASSUMED** 12.0 mass % nitrogen on polymer solids
within the published E range of 11.8–12.3% [S]. Acid composition controls
nitrogen content, while pulp choice and boiling affect viscosity [U].
The corresponding acid composition is unknown. A product assay alone cannot
specify it.

- Receive solid dissolving wood pulp (cotton linters as an alternative),
  fresh liquid acids, water, ethanol and neutralising reagent. Pulp moisture,
  purity, chain length, acid assays and reagent specification remain open.
- Include nitration, spent-acid separation and regeneration, and absorption
  of nitrous gases to return nitric acid. Track residual NOx at the vent [U].
- Include boiling in water for stabilisation and viscosity adjustment [U].
  **Unsourced rationale for stabilisation** — removal of residual acidity
  to reduce the risk of decomposition.
  Include dewatering, alcohol displacement and solvent recovery. A water-wetted
  sale would bypass alcohol displacement and require its own product basis.
- Include neutralisation of acidic wash and purge waters [U]. Report nitrate
  in the neutralised effluent separately from pH. Track solids, solvent losses
  and remaining treatment beyond this gate without assuming discharge compliance.

Exclude upstream feed manufacture, downstream effluent polishing, transport,
chips, dispersions, coating formulation and use. Keep the product wet through
dispatch. Self-reactive decomposition and rapid burning are concerns, and
loss of wetting agent can leave material sensitive to heat or shock [H].
Ethanol also presents a vapour fire hazard. The selected sales specification
does not establish safe handling conditions.

## Theoretical check per tonne shipped

**ASSUMED** pure cellulose equivalent, complete retention of the cellulose
backbone, no side reactions or losses, and ethanol as the only retained liquid.
This assumption excludes the up to 5% water allowed by [S].
Dry mass here is an accounting quantity. For mean substitution x per
anhydroglucose unit, atom conservation gives

```text
C6H7O2(OH)3 + x HNO3 → C6H7O2(OH)(3−x)(ONO2)x + x H2O
```

With molar masses in kg/kmol, the nitrogen fraction is
`14.007 x / (162.141 + 44.997 x)`. The assumed assay gives x ≈ 2.2605.
The 700 kg polymer contains 84 kg N, equivalent to 5.997 kmol of ester
groups. Derived masses rounded to 0.001 kg give the following check.

| Net input | kg | Net output | kg |
| --- | ---: | --- | ---: |
| Cellulose equivalent | 430.153 | Polymer in product | 700 |
| Nitric acid consumed, pure equivalent | 377.883 | Reaction water | 108.036 |
| Retained ethanol | 300 | Ethanol in product | 300 |
| Total | 1108.036 | Total | 1108.036 |

Nitrogen closes at 84 kg in nitric acid and 84 kg in product. Sulfuric
acid has zero stoichiometric consumption. For each acid, an internal return
of R kg pure equivalent enters and leaves the recovery loop equally at
steady state. Neither R nor gross circulation follows from this check.
Actual fresh acid must also cover net losses. Reconcile nitrogen in vent gas,
drains and rejected solids before assigning any recovery credit. Reaction
water excludes feed moisture and wash water.

## Supply and utility interfaces

Confirmed here means a library entry exists. All connections to #1469 remain
candidates. See `coverage.yaml` and the respective process design notes.

- Confirmed `nitric-acid-1` and `nitric-acid-concentrated-1` offer different
  acid strengths. Check required assay before choosing a supply path. Avoid
  counting the concentrator's upstream acid twice.
- Confirmed `sulfuric-acid-1` is a candidate for makeup. Confirmed `oleum-1`
  is conditional on a demonstrated regeneration requirement and excluded
  from the base inputs.
- [Open coverage](../open-coverage.md) lists nitrocellulose under cellulose
  derivatives and proposes cellulose from `kraft-pulp-1` as a proxy for
  dissolving pulp. The process supplies market kraft pulp. Using it as an
  inventory proxy does not establish dissolving-grade purity.
  `viscose-staple-1` is a brief
  consuming dissolving pulp and provides no production coverage for that feed.
- Review absorption in `nitric-acid-1` and acid recovery in `nitrobenzene-1`
  as operation analogues. Fibre separation needs independent evidence.
  Inventory steam for boiling and recovery, cooling for reaction and
  condensation, power for separation and circulation, and water for washing.

## Evidence and next decision

The weakest numbers are the assumed assay and ideal retention. Neither the
supplier grade nor the theoretical closure benchmarks plant yield. Seek a
matched wet-product inventory with pulp assay, fresh and recovered acid,
solvent makeup, utilities including fuel, and measured vent and drain loads.
Reaction and viscosity kinetics, conversion, selectivity, phase equilibrium
for recovery, corrosion compatibility and thermal safety data remain open.

Keep the milestone at reference collection. Review this defined brief against
the primary production text and an independent plant inventory before
acceptance. The next proposed deliverable is a gate inventory with separate
recycle measurements. Project review and field updates remain pending.
No balanced PFD or 3D work is authorised by this brief.

### Source register and reuse

- **[U]** [Cellulose Esters, Ullmann’s Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a05_419.pub2),
  online revision pub2, §1.3, pp. 336–350, especially §1.3.4, pp. 340–345.
  Production sections reported read in #1469. Route, stabilisation and
  effluent scope above rely on that discovery summary. Full text not
  independently checked here. No design values taken from the chapter.
- **[S]** [Synthesia, Industrial nitrocellulose](https://www.nitrocellulose.cz/en/industrial-nitrocellulose/),
  public E-type listing, nitrogen, viscosity test, wetting agent and water
  limits, and minimum moisture for transport and storage. Product benchmark only.
- **[H]** [NOAA CAMEO Chemicals, Nitrocellulose with alcohol](https://cameochemicals.noaa.gov/chemical/12089),
  public hazard and reactivity excerpts reviewed for dry-out risk.
  Confirm the actual grade against its supplier safety data sheet.

Only original scope notes, cited facts and derived arithmetic are used.
No reproduction rights assumed for source text, tables, figures or standards.
No licensed database values used.
