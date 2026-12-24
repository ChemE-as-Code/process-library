---
schema: cheme/narrative/v1
sections:
  - id: FER
    title: Fermentation
    blocks: [FER]
    cases: [design]
    modes: [normal]
  - id: DSP
    title: Acidification, evaporation and granulation
    blocks: [DSP]
    cases: [design]
    modes: [normal]
unresolved: []
---

# L-Lysine feed-grade granulate by fermentation (concept)

## FER Fermentation

**Purpose.** Convert glucose and ammonia to lysine and cell mass in aerated fed-batch fermenters (modelled as one continuous year average).
**Boundaries.** Syrup, ammonia, water, salts and air in; broth and off-gas out.
**Assumptions and open points.** Strain performance is a laboratory fed-batch result, not plant performance; off-gas oxygen, salts and broth density are assumed (DESIGN.md D-003 to D-008).

Glucose syrup (60 wt%), ammonia, process water, medium salts and sterile air enter stirred
fed-batch fermenters, where a Corynebacterium glutamicum lysine producer converts the sugar to
lysine at 120 g/L (the strain of the article: 0.55 g/g yield, 4.0 g/(L h); a laboratory fed-batch result of an engineered strain, Becker et al. 2011, not demonstrated at plant scale). The yearly average is
modelled as one continuous reactor. Part of the sugar carbon goes to cell mass, the remainder
to carbon dioxide; the gas leaves as dry off-gas that still holds 17 mol% oxygen (assumed).

## DSP Acidification, evaporation and granulation

**Purpose.** Turn the broth into a feed-grade lysine sulfate granulate.
**Boundaries.** Broth and sulfuric acid in; granulate, evaporator condensate and dryer vapour out.
**Assumptions and open points.** Acid excess, 50 wt% water after evaporation and 3 wt% moisture are assumed (D-005, D-007); energy is not quantified (D-009).

The broth is acidified with sulfuric acid to lysine sulfate (2 lysine to 1 acid), evaporated to
about half its mass as water and spray granulated to 3 wt% moisture. All broth solids stay in
the product, which is the feed-grade route of the article; the granulate carries 55 wt% lysine
(the article's typical value, reached by lumped medium salts, see DESIGN.md D-006). The
conventional route (cell removal, ion exchange, crystallisation as the hydrochloride) is not
modelled.

Per hour at 50 kt/a lysine: 18.9 t of syrup, 1.5 t ammonia, 49 t air, 35 t process water, 2.1 t
sulfuric acid in; 11.4 t granulate, 52 t off-gas and 35 t evaporator condensate out. Energy
balances and utilities are not quantified yet.
