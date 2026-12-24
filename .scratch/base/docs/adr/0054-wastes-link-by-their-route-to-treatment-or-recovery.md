# 0054. A waste links by its stated route to a treatment at the level of its carbon, or to recovery

- **Status:** Proposed, 2026-12-13
- **Deciders:** the owner, as the library's maintainer (drafted by an agent session for #309)
- **Scope:** the LCI pipeline's shared vocabulary `lci/mappings.yaml` (`technosphere:` treatment
  entries, `proxies:`, `cutoff_exclusions:`, `substitution:`), the open background file
  `lci/open/waste-treatment.yaml` and the per-process overrides
  `processes/<id>/lca/mappings.yaml`. It applies the cut-off rules of
  [ADR 0007](0007-cut-off-system-model-and-allocation-hierarchy.md) and
  [docs/system-model.md](../system-model.md) section 3 and the direction rule of
  [ADR 0042](0042-an-output-never-links-to-a-supply.md) to the wastes of the library; it adds no
  build code.

## Context

On 2026-12-13 the default build had 750 mapping gaps, of which 333 were exchanges without a
chemical slug (#309): residues, purges, vents, tars, spent catalysts and adsorbents, rinse water
and inerting nitrogen leaving a plant, and some inputs. The system model already says where a
waste goes (section 3): waste treatment without recovery stays in the producer's system as a
technosphere exchange to a treatment activity; waste to recycling or energy recovery leaves it
burden-free (a cut-off exclusion); an exported fuel or steam is a co-product, never a treatment.
ADR 0042 says an output links only to an entry marked `treatment: true` or to a cut-off
exclusion. What was missing was the vocabulary: the library had treatment entries for
wastewater, cooling water, cold and inert landfill only, no flare entry (the registry's
`flare-gas` utility had none), no entry for incineration or a hazardous-waste landfill, and no
exclusion for energy or material recovery.

Core's datasets state each waste's route in words (`treatment.route`, `link.missing`) and its
composition. Two difficulties:

1. **Routes with alternatives.** Many routes name two ("to the fuel gas or flare", "to metal
   recovery or hazardous-waste landfill").
2. **The burden of thermal treatment is mostly the waste's own carbon.** A per-kg treatment of an
   average waste (the licensed backgrounds' convention) is wrong by a factor of ten for a lean
   vent: adiponitrile-1 sends 25 t/h of nitrogen with 0.3 wt% carbon to its thermal oxidiser, and
   an average hazardous waste would count about 2 kg CO2 per kg of it. A dataset does not count
   that CO2 itself (the producers expect the treatment to carry it), except where it says so
   (tris-1, tris-hydrochloride-1).

Options considered for (2): one average activity per treatment (simple, wrong for the lean and the
rich streams); the CO2 as an emission of each dataset (a core change, and the build has no way to
add an elementary flow to an output); **levels of the waste's fossil carbon**, chosen per exchange
from its stated composition (this decision).

## Decision

- **The route the dataset states first decides.** A waste or vent is linked by the first route its
  dataset names (`treatment.route`, else the exchange title and `link.missing`), through an
  override in the process's `lca/mappings.yaml` that cites it:
  - **energy recovery** (the site's fuel-gas header or boiler, an incinerator or furnace with heat
    recovery, a cement kiln, an anaerobic digester): the cut-off exclusion `energy-recovery`;
  - **material recovery** (a metal reclaimer for a spent catalyst, thermal regeneration of a spent
    adsorbent, acid recovery, the recovery and sale of a residue's components, condensate re-used
    as make-up, bottom ash to metal recovery and aggregate): the cut-off exclusion
    `material-recovery` (spent sulfuric acid keeps its own exclusion, `spent-sulfuric-acid`);
  - **a flare**, for a hydrocarbon-rich gas: `chemical: flare-gas`, the treatment entry of the
    registry utility, so `prefer_atlas` links processes/utility-flare; the gas is counted as
    methane;
  - **thermal treatment without recovery**: `incineration-cNN` for a liquid, sludge or solid (a
    hazardous-waste incinerator), `thermal-oxidation-cNN` for a vent gas (a thermal oxidiser);
  - **wastewater treatment** (an effluent, rinse water, a purge to biological treatment, a
    dissolved consumable): the existing `wastewater` entry, by mass;
  - **landfill**: `inert-waste-landfill` for a mineral, non-hazardous solid, the new
    `hazardous-waste-landfill` for a soluble, reactive or contaminated one (salt cakes, spent
    desiccants, catalysts not recovered, flue-gas cleaning residue);
  - **heat taken into a refrigeration brine** (kWh): `chilled-water`, whose levels pick the brine
    (ADR 0049).
- **Carbon levels.** NN is the waste's fossil carbon in wt%: incineration at 0, 15, 30, 45, 60, 75
  and 90, thermal oxidation at 0 to 75 in the same steps. An override names the level nearest to
  the carbon of the exchange's stated composition (elements by the formulas the dataset gives,
  IUPAC 2021 atomic weights), or an ASSUMED carbon content with its reason when the dataset
  states no composition (spent activated carbon 60 wt%, polyolefin film 75 wt%). A level stands
  for every waste within 7.5 wt% C of it, so its CO2 is within about 0.27 kg per kg of the
  waste's own. Where the dataset counts the waste's CO2 itself, the level is c00.
- **What a level counts.** In the open background profile (ADR 0052), `lci/open/waste-treatment.yaml`:
  the waste's carbon burnt to fossil CO2 (44.009/12.011 kg per kg C) plus an ASSUMED support fuel
  (heat from natural gas: incineration 2.0, 1.5, 0.5 and 0.2 MJ/kg from c00 to c45 and above;
  thermal oxidation 0.3 MJ/kg up to c15, 0.1 above) and power (0.1 and 0.02 kWh/kg). The c00
  levels carry no CO2 of the waste, so they are unit proxies that both builds resolve through
  their inputs. In the default build the other levels name the background's average hazardous
  waste incineration (not checked: no ecoinvent licence), which does not keep the level; a
  curator with a licence checks and may refine them. Flue-gas cleaning reagents, residues, the N2O
  and CO of the combustion and infrastructure are not counted.
- **Hazardous-waste landfill** (open profile): the inert landfill's operation and transport (DESNZ
  2026) plus an ASSUMED 0.1 kg of cement clinker per kg as the stabilisation binder.
- **No credit in the substitution variant yet.** `energy-recovery` and `material-recovery` map in
  `substitution.technosphere` to the placeholder proxy `recovery-no-credit` (a zero input): the
  avoided heat or material of each waste is not curated, so the variant leaves these flows
  burden-free as the cut-off build does.
- **What stays a gap** (reported, not linked): exported steam (a co-product, ADR 0042); inerting
  nitrogen that leaves to air unchanged through a vent or a flare (core should write it as
  released, not as an output to treatment; through a thermal oxidiser it is heated there and links
  `thermal-oxidation-c00`); a stream that lumps a sold by-product with a waste (aluminium-1's bath);
  a vent whose load is counted elsewhere (iodomethane-1's adsorber vent).

## Consequences

- 213 of the 750 mapping gaps close in the default build and in the open profile, without a new
  gap of link `open`; 27 slug-less inputs get their registry slug, so they now wait for a
  technosphere entry of that chemical.
- The climate burden of thermal treatment follows the waste's carbon instead of an average, in the
  open profile. The support fuel, power and binder figures are ASSUMED and the levels are a
  screening device: a waste-specific incineration model (by composition, heating value and water)
  is the follow-up.
- Energy recovery is cut off as the system model says. A purge or residue burnt on site with heat
  recovery therefore carries no CO2 in its producer's dataset; the user of the heat does. A
  licensed background (ecoinvent cut-off) charges the incineration of a waste to its producer even
  with energy recovery, so the two differ for these flows; the difference is the methodology's,
  recorded here, and the owner and an LCA expert decide on it with section 3.
- The first-route rule is mechanical: where a dataset names its preferred route second, its
  author reorders the route or overrides the decision in the process's mappings.
- New ADR numbers drafted in parallel may collide with this one; renumber on merge.

## Evidence

- `lci/mappings.yaml`: the waste-treatment blocks of `technosphere:` and `proxies:`, the exclusions
  `energy-recovery` and `material-recovery`, `substitution` (`recovery-no-credit`).
- `lci/open/waste-treatment.yaml`: `flare-gas-m3`, `hazardous-waste-landfill`, `incineration-c15`
  to `-c90`, `thermal-oxidation-c15` to `-c75`.
- The overrides of 101 processes (`processes/<id>/lca/mappings.yaml`, the block headed
  "Waste, recovery and slug-less inputs").
- `scripts/build_lci.py --strict`: mapping gaps 750 before, 537 after; `--background open`: 0
  exchanges without an open target before and after; `--system-model substitution` builds.
