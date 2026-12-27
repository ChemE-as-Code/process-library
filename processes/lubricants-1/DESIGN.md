# Design decisions

Finished ISO VG 46 hydraulic oil by batch blending, library issue
ChemE-as-Code/process-library#1071. Concept stage. The numbers live in `process/*.yaml`,
`lca/lca.yaml` and `scripts/balance.py`; this file keeps the reasons.

## Source register

| id | source | used for |
|---|---|---|
| SRC-1 | Gund, V. (2026), IJERT 15(10), DOI 10.5281/zenodo.23877973, CC BY 4.0: Table 1 (base oils), section on blend construction, Table 3 (reference blend F-0), Table 4 (finished oil) | formulation, blending temperature and time, filter rating, densities, viscosities |
| SRC-2 | Cragoe, C.S. (1929), NBS Miscellaneous Publication 97, section VII, equation 5, DOI 10.6028/NBS.MP.97 | heat capacity of petroleum oils from density and temperature |
| SRC-3 | US 9,771,540 B2 (ExxonMobil), description: additive package and dithiophosphate ranges | independent check of the additive dose |
| SRC-4 | Chodyniecki, A., Lubes'n'Greases, 1 July 2024, a vendor's contributed article | the only per-tonne blending energy read (D-007) |
| SRC-5 | North Atlantic, web page on its lubricants business, read 2026-12-24 | scale of an operating blending plant |

Ullmann's lubricant articles, named in the issue, were not read or used.

## D-001 Product, route and boundary (2026-12-24)
Decision: one finished grade, a mineral anti-wear hydraulic oil ISO VG 46, made by batch blending
of two API Group II base oils with additives. In: base oils and additives at the battery limit.
Out: filtered oil in bulk. Packaging is outside.
Reason: SRC-1 calls hydraulic fluids the largest class of industrial lubricants and grades 32, 46
and 68 the usual ones, and it publishes a complete formulation. Batch blending is what it did.
Scale of the routes: SRC-5 states about 200 kt/a for the Gravenchon blending plant (lubricants,
all grades; it does not say which blending method). No open scale figure was read for in-line
blending, so the routes are not ranked by scale.
Rejected: in-line blending (no open data read); an engine oil (a viscosity modifier and a detergent
package with no open formulation read). Synthetic oils, solid lubricants and greases are out of
scope.

## D-002 Capacity (2026-12-24)
25 kt/a in 8000 h/a, 3125 kg/h. ASSUMED: one dedicated train, an eighth of SRC-5's plant.

## D-003 Formulation, base oil grades and viscosity (2026-12-24)
Decision: SRC-1's virgin-oil reference blend. Additives as supplied, in wt% of the blend: zinc
dialkyldithiophosphate 0.45, alkylated diphenylamine 0.25, hindered phenolic ester 0.15, rust
inhibitor 0.06, metal deactivator 0.03, demulsifier 0.015, pour point depressant 0.10, siloxane
defoamer 0.005: 1.06 in all. Base oil is the balance, 98.94, light to heavy 72:28 by mass.
- SRC-1 prints 1.1 for its additive total and 98.9 for the base oil; its own lines add to 1.06, so
  the base oil is closed by difference.
- Independent check: SRC-3 prefers 0.6 to 2.0 wt% for a hydraulic oil's additive package and 0.2 to
  1 wt% for the dithiophosphate. Both hold here.
- SRC-1's N150 and N500 (5.31 and 11.02 mm2/s at 100 C) are matched to lube-base-oils-1's medium and
  heavy neutral (nominally about 6 and 10).

**Viscosity is screened, not predicted.** The Refutas rule gives 6.86 mm2/s at 100 C for the
library's nominal grades, beside 6.84 measured on SRC-1's oil. The same rule on SRC-1's own base
oils gives only 6.40 at 100 C and 40.9 at 40 C, against 6.84 and 46.2 measured, and 40.9 is below the
grade's lower limit of 41.4. About 40 % heavy oil would be needed to reach 46. So SRC-1's ratio and
its viscosities do not fit each other under this rule, and the cause is not known. The ratio is kept
because it fits the library's grades. A plant would set it from measured viscosities. Moving it
between 28 and 40 % changes the LCI little: both grades carry the same burden per kg, because
lube-base-oils-1 allocates by one heating value.

## D-004 Process conditions (2026-12-24)
Blending at 60 C, 45 min of agitation and 2 um absolute filtration are SRC-1's laboratory conditions,
carried to plant scale (ASSUMED to hold). Its stirrer speed is not scaled, and its 24 h rest before
testing is not modelled. Feeds at 20 C, product at 40 C and all pressures are ASSUMED.

## D-005 Batch, losses and wastes (2026-12-24)
Decision: 20 t batches, 6.4 h each, 1250 a year on one vessel (`process/recipe.yaml`). ASSUMED
except the 45 min. The vessel is occupied all the time, so there is no spare capacity.
Oil loss 0.2 % of the blend with filter elements, samples and drains, and 20 g of filter elements
per tonne: ASSUMED, no open figure was read. One dedicated train needs no flushing between grades; a
multi-product plant does. The waste oil goes to re-refining.

## D-006 Heat and power (2026-12-24)
`scripts/balance.py`: the base oil is heated to 333.6 K so that the blend with the cold additives is
at 60 C, 68.2 kW on average; the product cooler takes 34.6 kW. Heat capacity from SRC-2, which states
an average error under 2 %. Electricity 7.1 kW: charge pump 500 kPa, filter and loading pump 800 kPa,
both at 50 % efficiency, and 1 kW/m3 of agitation for 1.25 h per batch, all ASSUMED. Not counted:
vessel heat loss (about 2 kW, a cut-off in `lca/lca.yaml`), pump heat, heat recovery.

## D-007 Energy against the literature (2026-12-24)
Heat and electricity are 24.1 kWh/t. SRC-4 gives about 95 kWh/t as the average of lubricant
blending, without saying what it covers; it is written by a vendor of a competing low-energy method.
The gap is not explained by a source. Tank farm and pipe heating, which this model leaves out, are a
likely part of it. Treat the energy figure here as a lower bound.

## D-008 LCI links and gaps (2026-12-24)
- Base oils: lube-base-oils-1, product:BO2 and product:BO3.
- Antioxidants and minor organic additives: the shared `specialty-organic-additive`, a generic
  screening estimate.
- Gaps: the zinc dithiophosphate (a zinc, phosphorus and sulfur compound that no entry fits), the
  siloxane defoamer, the filter elements and their incineration. The two additives are 0.46 % of the
  product mass.
- The shared `lube-oil` entry of `lci/mappings.yaml` still stands for finished oil by the medium
  neutral base oil. Pointing it here is a change of the shared vocabulary for its own PR.

## Limits
- L-1: one laboratory formulation from one single-author paper; no plant data.
- L-2: every component is a stand-in molecule or a lump, good for mass only.
- L-3: viscosity index, pour point, foaming and wear performance are not modelled.
