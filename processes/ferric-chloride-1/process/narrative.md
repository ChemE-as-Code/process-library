---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: DIG
    title: Scrap digestion
    equipment: [T-101, P-101, R-101, P-201]
    blocks: [DIG]
    cases: [design]
    modes: [normal]
  - id: CHL
    title: Chlorination, flash and product
    equipment: [E-201, C-201, V-301, K-301, E-301, P-301, E-302, P-302]
    blocks: [CHL]
    cases: [design]
    modes: [normal]
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Do not repeat values here: refer to the operating case in `process/flowsheet.yaml`. No control
loops, sequences or trips are defined yet (concept stage).

## DIG Scrap digestion

**Purpose.** Dissolve steel scrap (counted as iron) in dilute hydrochloric acid to an iron(II)
chloride liquor (D-003, D-004).

**Boundaries.** From the scrap (S1), the 33 wt% acid (S2), process water (S3) and the condensate
returned from the flash (S22) to the liquor pumped to the chlorination column (S8); the hydrogen
off-gas (S7) leaves to atmosphere.

**Normal operation.** T-101 dilutes the acid with process water and the condensate. R-101 is a
stirred digester near 40 C at atmospheric pressure; the iron dissolves completely and the
hydrogen formed leaves saturated with water. The reaction heat is removed with cooling water
(Q1). P-201 sends the liquor to C-201.

**Assumptions and open points.** Complete conversion of the iron fed, no HCl or impurities in
the off-gas, no undissolved residue (D-004, I-02, I-06). The 40 C is chosen in the patent's
preferred 35-45 C (A-22); the model leaves a trace of acid where the patent keeps iron in excess
so that none remains (D-003, A-21).

## CHL Chlorination, flash and product

**Purpose.** Oxidise the iron(II) chloride with chlorine to iron(III) chloride and concentrate
the solution to 40 wt% using the reaction heat (D-005, D-006).

**Boundaries.** From the liquor (S8) and chlorine (S11) to the product to storage (S20), the oxygen
vent (S13) and the condensate (S22) back to T-101.

**Normal operation.** E-201 warms the liquor with low-pressure steam before it joins the large
recycle of product solution at the top of C-201. Chlorine enters at the bottom and is absorbed
completely; its oxygen leaves at the top. The column outlet runs warmer than the feed by the
heat of reaction. V-301 flashes the outlet under vacuum (K-301): the evaporated water goes to
E-301 and back to digestion as condensate; P-301 returns most of the flashed solution to C-201
(S-301) and E-302 cools the rest to storage.

**Assumptions and open points.** No electrolyte property model: duties rest on the simplified
enthalpy basis of D-007. The chlorine scrubber, the vent water and heat integration between
E-201 and E-302 are open (I-04, I-06).
