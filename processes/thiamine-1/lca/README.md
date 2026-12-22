# LCA of thiamine-1

Cradle-to-gate LCI per kg of dried thiamine chloride hydrochloride (`lca.yaml`), generated files by `cheme assess lca --inventory --write`
(`inventory.csv`, `gaps.csv`, `dataset.yaml`, `manifest.json`, `results.*`).

- **Allocation:** economic, shares THCL 0.9570 and recovered methanol 0.0430 with ASSUMED prices (DESIGN.md D-014).
- **Linked to library producers:** acrylonitrile-1, ammonia-1, chlor-alkali-1 (chlorine, caustic soda), acetic-acid-1, ethanol-1,
  hydrogen-peroxide-1, hydrogen-chloride-1; steam as heat; water, electricity, cooling water and wastewater by the shared mappings.
- **Gaps** (`gaps.csv`): methyl formate, sodium methoxide, 2-chloroaniline, acetamidine hydrochloride, 3-pentanone, butanol, acetylbutyrolactone,
  ethyl acetate, carbon disulfide, anhydrous HCl; the incineration and scrubbing of the wastes (the salt cake is linked to the shared inert landfill; the CO2 vent is a fossil emission). A result without a background is a gap,
  never zero: `results.md` therefore gives no impact total (ADR 0029).
- `utilities.json` is written by `scripts/thiamine_balance.py` (the duties behind the energy streams).
- `factors.yaml` carries only the packaged open screening factors (no factor applies to this plant: the DESNZ profile is for Great Britain).
- **Screening chain** (`screening/`, DESIGN.md D-019): not an output of this folder's `cheme assess lca`. `scripts/lca_chain.py` links the library's
  upstream datasets (recursively), open utility factors and stoichiometric proxies for the ten gaps in a scratch copy and runs core there:
  `screening/chain-results.md` (core's report, with the gaps left) and `chain-contributions.csv`; `scripts/lca_range.py` writes `chain-range.md` and
  `chain-range.csv`: **25.6 kg CO2-eq per kg** (economic shares), range 17.5 to 42.4, floor 14.0 without the proxies.

<!-- allocation-note: begin -->
## Allocation in inventory.csv

<!-- written by scripts/lca_allocation_notes.py from lca/results.md, lca/lca.yaml and
lca/inventory.csv; after cheme assess lca --write run it again, do not edit by hand -->

This plant has co-products. The burdens are allocated by **shares** (`lca.yaml`, `results.md`): THCL 95.7 %, MEOHR 4.3 %. The functional unit, 1 kg THCL, carries **95.7 %** (factor 0.957 in `inventory.csv`).

The `quantity` column of `inventory.csv` (per 1 kg THCL) holds two bases:

- **allocated**: every row whose `mapping` is not `coproduct` (feeds, utilities, emissions, wastes and, where present, construction, maintenance, transport and end-of-life) is the plant's physical flow per 1 kg THCL times 0.957. Divide it by 0.957 for the physical flow.
- **unallocated**: the co-product rows (THCL, MEOHR) are the physical amounts that leave the plant with 1 kg THCL.

The `plant` column (the plant's flow per hour, or over its life) and `dataset.yaml` (per hour of operation) are unallocated.
<!-- allocation-note: end -->
