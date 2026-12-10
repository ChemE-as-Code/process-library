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
