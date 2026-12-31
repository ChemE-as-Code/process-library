# Nuclear fuel fabrication for commercial light-water reactors

The saleable product is a **finished, fresh fuel assembly** for a commercial
light-water reactor (LWR). The fabrication boundary starts when the plant
receives a cylinder of enriched uranium hexafluoride (UF₆) and ends when it
ships the finished assembly. Powder, pellets and individual rods are
intermediates. Transport to the reactor and reactor loading fall outside the gate.

## Feed declaration

The received UF₆ is a **declared black-box input**. The US Nuclear Regulatory
Commission (NRC) describes solid UF₆ arriving in containers at commercial LWR
fabricators in [Fuel Fabrication](https://www.nrc.gov/materials/fuel-cycle-fac/fuel-fab),
first paragraph below the page contents. The cylinder is the receiving unit
specified for [candidate #2860](https://github.com/ChemE-as-Code/process-library/issues/2860).

**ASSUMED incoming assay basis.** Use up to **5 wt% uranium-235** by mass
of uranium in the cylinder contents. Fluorine contributes nothing to the
denominator. The NRC publishes this upper bound for traditional LWR fuel
pellets in [Fuel Cycle](https://www.nrc.gov/materials/new-fuels), opening
paragraph, first sentence. Applying it at receipt assumes the same uranium
isotopic composition through fabrication. The bound gives no measured assay
for a particular shipment.

## Documented fabrication route

The NRC's [Fuel Fabrication](https://www.nrc.gov/materials/fuel-cycle-fac/fuel-fab)
overview immediately above the typical LWR plant illustration describes the
route from receipt to assembly. The IAEA's [Technical Reports Series No. 460](https://www-pub.iaea.org/MTCD/Publications/PDF/trs460_web.pdf#page=116),
“Fuel fabrication facilities”, details pellet finishing and rod construction.

1. **Conversion.** The plant converts the received UF₆ to uranium dioxide (UO₂) powder.
2. **Pelletising and finishing.** Pressing shapes the powder into pellets.
   Sintering consolidates the ceramic, then grinding brings the pellets to their final dimensions.
3. **Rod loading.** The fabricator loads finished pellets into zirconium-alloy tubes and seals the rods.
4. **Assembly.** The fabricator secures the rods in a supporting structure.
   The complete assembly crosses the outlet at shipment.

**OPEN — fabrication evidence.** A plant-specific material balance would
need a documented assembly design, its uranium loading and hardware inventory,
and the split between recycled scrap and losses during pellet finishing.

## Scope decision

The [split from #1166](https://github.com/ChemE-as-Code/process-library/issues/1166#issuecomment-8232654676)
and [coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)
exclude all isotope separation and enrichment permanently. The exclusion
covers separative work, cascade configuration, centrifuge and diffusion
equipment, and enrichment throughput. See also [parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306).
