---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: MMP, title: MMP synthesis, equipment: [R-101, V-101, C-101], blocks: [MMP], cases: [design], modes: [normal]}
  - {id: HYD, title: Hydantoin synthesis, equipment: [R-201], blocks: [HYD], cases: [design], modes: [normal]}
  - {id: SAP, title: Saponification and NH3/CO2 stripping, equipment: [E-301, R-301, T-301, V-302], blocks: [SAP], cases: [design], modes: [normal]}
  - {id: CRY, title: "Crystallisation, centrifuges, purge and evaporation", equipment: [R-401, V-401, F-401, EV-401], blocks: [CRY], cases: [design], modes: [normal]}
  - {id: DRY, title: Drying, equipment: [DR-501], blocks: [DRY], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## MMP MMP synthesis

**Purpose.** Adds methyl mercaptan to acrolein to make 3-(methylthio)propanal (MMP).
**Boundaries.** From the acrolein and mercaptan feeds (S1, S2) and the loop's circulation (S3R) to the distilled MMP (S7), the
off-gas to thermal oxidation (S5) and the heavy-ends residue (S8).
**Normal operation.** Both feeds are dosed separately into the circulating MMP of the loop
reactor R-101 (about 10 kg circulated per kg drawn) at 40 C, the mercaptan 0.2 % above the MMP
formed; cooling water removes the heat of addition (Q1). M101 in the flowsheet is a modelling
mixer for the two feed points. The lights
stripper V-101 sends the unreacted acrolein and mercaptan to the off-gas; the vacuum column
C-101 takes MMP overhead.
**Assumptions and open points.** The feed ratio must be held tightly: an acrolein excess
polymerises, a mercaptan excess goes to the off-gas. The thermal screen (DESIGN.md D-013) asks
for feed trips on loss of circulation or cooling.

## HYD Hydantoin synthesis

**Purpose.** Converts MMP with HCN, ammonia and CO2 to 5-(2-methylthioethyl)hydantoin.
**Boundaries.** From the MMP (S7), the HCN (S10), the ammonia make-up (S11) and the recycled
NH3/CO2 liquor (S24) to the hydantoin solution (S13).
**Normal operation.** The feeds are mixed into the loop of R-201 at 1.6 MPa(a) and react at
115 C in the loop and its tubular after-reactor; HCN is dosed in ratio to the MMP and the
ammonia make-up holds the NH3/MMP ratio.
**Assumptions and open points.** HCN service: containment, detection and the fate of the HCN
excess (hydrolysed to formate downstream) need a HAZOP at basic engineering.

## SAP Saponification and NH3/CO2 stripping

**Purpose.** Hydrolyses the hydantoin to potassium methioninate and recovers the NH3 and CO2.
**Boundaries.** From the hydantoin solution (S13), the recycled potassium liquor (S51) and the
KOH make-up and its lye water (S30, S30W) to the methioninate liquor (S34B), the NH3/CO2 liquor (S24) and the CO2 to
the crystallisers (S35).
**Normal operation.** The mixed feed is preheated against the stripper bottoms in E-301,
heated to 165 C in R-301 at 0.8 MPa(a); the stripper T-301 drives NH3, CO2 and water
overhead; V-302 condenses and absorbs them to the NH3/CO2 liquor returned to R-201 and passes
the surplus CO2 to R-401. The KOH make-up holds the potassium-to-hydantoin ratio.

## CRY Crystallisation, centrifuges, purge and evaporation

**Purpose.** Liberates and crystallises the methionine with CO2, separates and washes it, and
returns the mother liquor.
**Boundaries.** From the methioninate liquor (S34B), the CO2 (S35, S40) and the wash water (S41)
to the wet cake (S46), the CO2 vent (S45), the purge (S48), the condensate (S50) and the
concentrated liquor (S51).
**Normal operation.** CO2 at 300 kPa(a) and 35 C liberates the methionine in the stirred
crystallisers R-401 (with a defoamer); the surplus CO2 is vented from V-401; the centrifuges
F-401 separate and wash the crystals; 2 % of the filtrate is purged and the rest is concentrated
in the two-effect evaporator EV-401 and pumped back to the saponification.

## DRY Drying

**Purpose.** Dries the washed methionine to the product.
**Boundaries.** From the wet cake (S46) to the product (S53) and the exhaust (S52).
**Normal operation.** A steam-heated fluid-bed dryer and cooler; the exhaust passes filters
(dust not estimated).
