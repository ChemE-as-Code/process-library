---
stage: design-brief/v1
issue: 1030
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: web converting and coating
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: present
acceptance:
  brief:
    document: 1030-holography.md
    issue: 1030
    author: codex
  sha256: 6e0fba44d6548b8c36f34f4e196a7fcc151f9931440a658088573f3c12136b0c
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Balance uses 1,000 m² of accepted film, equal to 17.908 kg, with a stated factor to
          convert flows to one tonne. No throughput is claimed.
      feeds:
        state: present
        evidence: Balance lists 17.64 kg of PET carrier, 4.2 kg of wet lacquer at 25% solids and 0.142
          kg of aluminium wire. The solvent is not identified.
      product_grade_state:
        state: present
        evidence: Product selects embossed, metallised cold-transfer film on 12 µm PET with silver appearance,
          in 610 mm × 6,000 m reels without adhesive.
      route:
        state: present
        evidence: 'Routes selects coating and embossing a purchased web: solvent lacquer, warm shim embossing,
          then vacuum aluminium. The exact combination is declared unverified.'
      boundary:
        state: present
        evidence: Process and boundary runs from purchased treated film, lacquer and wire to slit reels.
          Film and resin making, mastering, shims, adhesive and lamination are outside.
      assumptions:
        state: present
        evidence: 'Labelled: densities, 4 g/m² wet coat, 40 nm metal, 80% wire use, 90% solvent recovery,
          5% total area loss and no dye coat.'
      comparison:
        state: absent
        evidence: Checked the whole brief. The commercial reel supplies the format and the 20,600 t/a
          site capacity is said not to represent this grade. No calculated result is set against a named
          reference on a common quantity.
      target:
        state: present
        evidence: Open points asks for a matched reel specification and run record with coat weight, metal
          thickness, release force and solvent recovery. This is a data record to obtain rather than a
          flowsheet output.
    consistency:
      confirmed: true
      evidence: Recomputed the 17.908 kg stack, 13.04 µm thickness, 1,050 m² inputs, trim and reject masses,
        solvent split and the 21.98175 kg closure. All agree with the product gauge and boundary.
    sources:
      confirmed: false
      evidence: 'Confirmed in the converter''s presentation: PET among the holography raw materials, the
        sequence of coating, UV embossing, metallising, lacquer coating and slitting, and 20,600 t/a of
        Indian holography capacity as of June 2024. The patent confirms the alternative of coating a uniaxially
        oriented film, stretching it again and metallising afterwards, with no continuous output stated.
        Unchecked: the supplier sheet, which alone carries the product definition, could not be read.'
    open:
    - 'The supplier technical sheet could not be read (excluded by a robots rule). It carries the whole
      product definition the brief adopts: the cold-transfer grade, the 12 micron carrier gauge that sets
      the 16.8 g/m2 in the balance, and the reel format. Needed: that sheet, or another public specification
      of the same grade.'
    deferred:
    - Solvent identity, recovery and fugitive split come with the dryer and recovery design.
    - Vacuum, dryer and chilled drum utilities, and cleaning wastes, need converter readings.
---
# Holography on silver PET transfer film

**Unreviewed discovery brief for [#1030](https://github.com/ChemE-as-Code/process-library/issues/1030) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity is **not assessed**.

## Product

The converter sells **embossed, metallised film for cold transfer**. API Holographics 113 [1] defines the commercial target. Choose its 610 mm × 6,000 m format with a 12 µm polyethylene terephthalate (PET) carrier. The buyer receives the carrier and reflective coating together, without adhesive. Silver describes the appearance. The metal specification below is our assumption.

## Routes and demonstrated scale

- **Coat and emboss a purchased web.** UFlex lists PET among its feeds and describes coating, UV embossing, metallising and slitting [2]. Its Indian holography capacity was 20,600 t/year in June 2024 across products including stamping foils and wide webs. API's smaller order format covers 3,660 m² [1]. Neither figure establishes throughput for this grade.
- **Integrate coating with PET orientation.** A patent [3] describes applying an aqueous coating between stretches and subsequently metallising and transferring the image. Demonstrated continuous output is **OPEN**. This route needs film stretching equipment inside the boundary.

Select purchased web because the commercial format and converting operations can be specified independently. Deployment of the exact solvent-based design below is **unverified**. The UFlex UV step gives no solvent recipe for API film.

## Process and boundary

Buy release-treated PET, embossable lacquer and aluminium wire. **ASSUMED** design choices include a release treatment already counted in the carrier mass and a single clear thermoplastic lacquer. Coat one face, evaporate the solvent into a recovery system, press the warm coating against a patterned shim and cool to retain the relief. Vacuum evaporate aluminium onto the relief, inspect for gaps and pattern defects, trim, slit and rewind. Omit a separate dye coat for the silver finish.

Exclude resin and film production, master origination, nickel shim manufacture, cores and packaging. The customer's adhesive application, lamination to board, carrier removal and printing are downstream.

## Balance per 1,000 m² of accepted film

This screening calculation tests mass closure. All inputs below except carrier gauge [1] are **ASSUMED**. Actual plant coefficients are **OPEN**.

- Process 1,050 m² through metallising. Remove 30 m² as edge trim and reject another 20 m² at inspection. Both carry the full layer stack.
- Use effective densities of 1,400 kg/m³ for PET, 1,000 kg/m³ for lacquer solids and 2,700 kg/m³ for aluminium. Apply 4 g/m² wet lacquer at 25% solids. Recover 90% of the evaporated solvent for export, with no residual solvent in the web.
- Deposit 40 nm aluminium uniformly at 80% wire utilisation. Collect the rest as chamber residue.

*Calculated* per square metre, the carrier weighs 16.8 g, dry lacquer 1 g and metal 0.108 g (density × thickness). The nominal stack is 13.04 µm including 1 µm of lacquer. Thus 1,000 m² weighs **17.908 kg**. Multiply the balance by 1,000 / 17.908 to obtain flows per tonne of accepted film.

| Stream (*calculated*, kg) | In | Out |
| --- | ---: | ---: |
| PET carrier | 17.640 | |
| Lacquer solids | 1.050 | |
| Lacquer solvent | 3.150 | |
| Aluminium wire (0.1134 kg deposited) | 0.14175 | |
| Accepted reels | | 17.908 |
| Edge trim | | 0.53724 |
| Off-spec film | | 0.35816 |
| Recovered solvent | | 2.835 |
| Solvent to air without further controls | | 0.315 |
| Chamber residue | | 0.02835 |
| **Total** | **21.98175** | **21.98175** |

*Calculated* residual (in minus out) is **0 kg**. Extra digits show closure only.

## Utilities, wastes and hazards

Meter dryer heat and recovery cooling against solvent evaporated. Record vacuum pump, evaporation source and chilled drum electricity per accepted area, including pump-down between reels. All utility intensities are **OPEN**.

Review flammable vapour accumulation, static ignition, hot surfaces and roll nips. Measure fugitive and stack emissions separately before crediting recovery. Check condensate purity before reuse. Segregate metal residue from coated PET trim and rejects. Recycling yield and cleaning wastes are **OPEN**.

## Links to the library

No existing process folder or discovery brief covers this transfer film. [Photographic film and paper](1616-photographic-film-paper.md) excludes holography. [Polymer film](996-polymer-film.md) and `polypropylene-1` concern the alternative polypropylene substrate. `pet-1` produces bottle resin and `aluminium-1` supplies an upstream metal reference. Film orientation and wire preparation would still need separate inventories.

## Source register

All three sources are publicly readable third-party documents. No open reuse licence is assumed. Only facts and original summaries are used.

1. [API Holographics, technical sheet 113](https://www.webpackaging.com/Up/Comp/1118/11847111/11847149-AOXQSMEI/f/113_holo_transfer_film_tis.pdf#page=1), supplier copyright. Product, carrier gauge and order dimensions from indexed sheet text.
2. [UFlex, June 2024 investor presentation](https://www.uflexltd.com/pdf/announcements/2024/SIGNED_UFLEX_NSEBSE_AM_24JUN24.pdf#page=28), company copyright. PDF pages 27–28 and 30 cover products, operations and combined capacity.
3. [US 2006/0154050 A1](https://patents.google.com/patent/US20060154050A1/en), published patent application. Alternative coating sequence only. No patent licence inferred.

## Open points

Obtain a matched reel specification and run record covering release force, optical density, metal thickness, dry coat weight, solvent identity and recovery. Reconcile wire purchases and chamber cleanout with measured deposition. Check accepted area per shift against trim, start-up rejects and downtime.

## Priority recommendation

**Keep P3.** Reassess discovery priority when a converter can link these measurements and utility readings to a saleable grade on one line.
