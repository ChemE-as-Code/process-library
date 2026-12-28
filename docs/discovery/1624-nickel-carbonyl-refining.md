# Nickel carbonyl refining

**Recommendation for [#1624](https://github.com/ChemE-as-Code/process-library/issues/1624)** — use pressure carbonyl refining of prepared metallic granules in Ontario, Canada. Copper Cliff provides an operator account of both product lines and the iron stream at one site. This P3 discovery brief awaits review under #306 and #174. No process ID, design approval or calculation maturity is assigned.

## Route and battery limits

The comparison uses the discovery notes for Ullmann §6.3 and Vale's facility description below.

| Decision | Atmospheric Mond | Pressure carbonyl reference |
| --- | --- | --- |
| Prepared crude nickel feed | Granular nickel oxide from sulfide roasting | Dry sulfur-bearing metallic granules from a converter plant |
| Reduction and activation | Hydrogen gas reduces oxide to metal, with water leaving. A sulfur source activates the metal. | Sulfur already present in feed. No separate hydrogen or sulfur activator input. |
| Carbonylation | CO near atmospheric pressure | Batch gas–solid contact with compressed CO at elevated pressure |
| Product finishing | Thermal deposition on nickel seeds for pellets or separate hot gas decomposition for powder | Circulating seeded pellet decomposers followed by electrically heated decomposers for powder from remaining vapour |

Exclude mining, oxide roasting, converter smelting, granulation and feed drying in both comparisons. The oxide alternative would include reduction and activation. Granulated matte would need its own assay and preparation case before substitution for metal.

From dry feed receipt include carbonylation, residue separation, vapour condensation, fractional distillation under CO, nickel carbonyl vaporisation and decomposition, CO recovery, compression and bleed withdrawal. Count only net solid pellet growth and collected solid powder at the gate. Transfer two co-products without credit:

- Liquid iron pentacarbonyl bottoms to further processing. Vale reports mixed carbonyls and converts them to ferronickel pellets onsite. End this model before that conversion.
- Solid carbonylation residue (dry basis) to external Cu, Co and precious-metal recovery. Slurry water and treatment burdens remain open.

## One tonne of refined nickel

Steady average over batches, kg per 1,000 kg contained Ni. Annual capacity unknown. **ASSUMED** screening case for arithmetic only, with no measured site yields:

- 1,250 kg dry feed at 84 wt% Ni gives 1,050 kg Ni. Allocate 1 kg to reactive Fe and 199 kg to retained material including sulfur and other metals. Overall Ni recovery = 1,000 / 1,050 = 95.238%. Residue = 50 + 199 = 249 kg.
- Ideal separation and complete decomposition of recovered nickel carbonyl give 900 kg pellets and 100 kg powder as pure Ni equivalents. Target high-purity Class 1 nickel subject to assay confirmation. Impurity limits, pellet diameter, powder morphology and commercial split are open.
- All reactive Fe leaves as Fe(CO)₅. Ignore nickel entrainment in bottoms, dissolved gases, dust losses and other reactions. No separate catalyst assumed.

Balanced reactions for the pressure case:

- Ni(s) + 4 CO(g) → Ni(CO)₄(g)
- Ni(CO)₄(g) → Ni(s) + 4 CO(g)
- Fe(s) + 5 CO(g) → Fe(CO)₅(g)

Using [CIAAW atomic weights](https://ciaaw.org/atomic-weights.htm) for rounded molar masses in kg/kmol (Ni 58.6934, Fe 55.845, CO 28.01), nickel binds and releases 1,000 × 4 × 28.01 / 58.6934 = **1,908.903 kg CO**. This stoichiometric circulation excludes excess carrier gas. Iron binds 1 × 5 × 28.01 / 55.845 = 2.508 kg CO.

**ASSUMED** closed CO loop with a 1% bleed of decomposition CO to external treatment, after carbonyl removal. Return 0.99 × 1,908.903 = 1,889.814 kg. Fresh purified CO gas replaces 19.089 kg bleed plus 2.508 kg exported with iron = **21.597 kg**. Recycle plus fresh supplies 1,911.411 kg, equal to total binding demand. Actual purge composition and recovery are unknown.

| External mass check | kg |
| --- | ---: |
| Granules + CO | 1,250 + 21.597 = 1,271.597 |
| Pellets + powder + bottoms + residue + bleed | 900 + 100 + 3.508 + 249 + 19.089 = 1,271.597 |

Absolute discrepancy / input = 0.000% at displayed precision. This checks bookkeeping only.

## Interfaces and limits

Reuse the existing `nickel` identity in `chemicals/chemicals.yaml` (catalyst make-up in `linear-alpha-olefins-1`). No matching refining route appears in `coverage.yaml`. From the linked issue scopes, keep primary production (#786) upstream, distinguish the [ferronickel brief](1623-ferronickel.md) for alloy production, and coordinate with carbonylation #1180 and related #1194 before opening children. Check bottoms purity and acceptance with `iron-pentacarbonyl` candidate #1598 to avoid counting the same iron twice.

- Source `carbon-monoxide` separately. A syngas producer such as `syngas-residue-pox-1` needs CO separation and polishing. For Mond only, evaluate `hydrogen-1` and sulfur from `sulfur-recovery-1` after confirming activator form.
- A future linked supply chain could replace the `nickel` mapping to the global Class 1 nickel market in `lci/mappings.yaml` for compatible purchases. Include upstream granule burdens and distribution first. Check powder-specific processing and allocation before substitution.
- Reuse compression, exchange and distillation models where validated. Include reactor cooling, condenser cooling, pellet heating and electric power for powder decomposition. **ASSUMED** powder electricity scales with powder mass, so demand here is 0.1 × the kWh per tonne of powder. No defensible specific consumption or installed power found. Steam, fuel, cooling and compressor duties also remain unknown.

**Hazard screen.** Extreme inhalation toxicity of Ni(CO)₄ makes maximum connected inventory, containment and dedicated leak detection design constraints across condensation, storage and recycle. Review fire and explosive decomposition potential, CO toxicity, iron carbonyl exposure and combustible nickel dust separately. Circulation per tonne gives no estimate of instantaneous inventory. No operating or protection settings are proposed.

**Next deliverable after review** — a block flow diagram showing the CO recycle and carrier gas path, purge treatment and co-product handoffs. Vale benchmarks the sequence only. Verify rotating reactor geometry, cooling coils and flow reversal before modelling. Obtain independent equilibrium and kinetic data, temperature and pressure ranges, batch duration, pass conversion, side reactions, selectivity and carbonyl splits. Test a cubic equation of state against measured CO–carbonyl vapour–liquid equilibria before selecting it. Materials compatibility, emissions and utility measurements remain prerequisites for a balanced PFD. No automatic progression to 3D.

## Evidence and reuse

- Vale Canada, [Copper Cliff Nickel Refinery environmental emergency response plan](https://valebasemetals.com/wp-content/uploads/2026/05/PGS-005914-03-ENV-ON-SUD-E2-Plan-Copper-Cliff-Nickel-Refinery.pdf#page=5), PGS-005914 Rev. 03 (2026), §2.1 p. 5 and p. 11. Public passages reviewed for feed, separation, finishing and local disposition.
- [Nickel, Ullmann’s Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a17_157), original edition per #1624, §4.4.2 pp. 56–57 (roasting), §6.3 pp. 71–76 (routes), §12 pp. 94–95 (products). Issue author reports reading production sections. Only issue notes reviewed here, pagination as supplied. Licensed pointer only.
- [NIOSH Pocket Guide, Nickel carbonyl](https://www.cdc.gov/niosh/npg/npgd0444.html), online entry 0444, exposure and symptoms sections reviewed for hazard screening.

Public access does not imply redistribution rights. Only factual summaries, original assumptions and arithmetic are used.
