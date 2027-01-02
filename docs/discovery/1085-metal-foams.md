---
stage: design-brief/v1
issue: 1085
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: metal fabrication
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
    document: 1085-metal-foams.md
    issue: 1085
    author: codex
  sha256: 3123c05a1e368a617e8c055a85e8898756176b3acf0548b67df17b4f006172da
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: 'Screening balance: an assumed basis of 1,000 kg of accepted panels, equal to 5 m3.
          Annual output is left open.'
      feeds:
        state: present
        evidence: 'Screening balance: 1,020 kg of primary aluminium ingot, 15 kg of calcium and 16 kg
          of titanium hydride per tonne of panels.'
      product_grade_state:
        state: present
        evidence: 'Product and route choice: bare closed-cell aluminium panels of the ALPORAS family at
          200 kg/m3. Panel dimensions, tolerances and surface criteria stay open.'
      route:
        state: present
        evidence: Product and route choice selects the calcium-thickened melt foamed with titanium hydride
          in batch-cast blocks over gas injection and powder compaction.
      boundary:
        state: present
        evidence: 'Gate and overlap: melting and skimming to sawing and inspection of bare panels. Feed
          manufacture, facing, bonding, packaging and use are outside.'
      assumptions:
        state: present
        evidence: Screening balance and Gas and heat checks label as assumed the additive denominators,
          trial losses, complete hydride decomposition, 2,700 kg/m3 matrix density and aluminium heat
          data.
      comparison:
        state: absent
        evidence: Checked and not found. The route table gives 900 kg/h for gas injection only and marks
          throughput open for the other two, so no quantity can be compared with the selected route.
      target:
        state: present
        evidence: 'Hazards and qualification: a reconciled batch record combining weigh sheet, oxide pickup,
          off-gas, density, cut dimensions, rejects and utility meters of one run.'
    consistency:
      confirmed: true
      evidence: 'The items that are stated agree. Recomputed: 1,051 kg in and out, 0.64 kg of hydrogen,
        30.36 kg of scrap, 92.6% void fraction, 4.77 m3 of pores against 25.35 m3 of gas (19%), and 987,870
        kJ of melting heat. Closure is by construction because scrap is the remainder, as the brief says.'
    sources:
      confirmed: false
      evidence: 'Confirmed in the text: only [D], that water brought in with wet scrap can cause molten
        metal explosions. Not read: [A] (the link gave only a redirect notice), [B] (the site reported
        itself unavailable), [C] and [E] (robots rule), [F] (host not reachable). The 1.5% calcium and
        1.6% hydride doses, the 680 °C foaming temperature, the 450 x 650 x 2,050 mm block, the 0.20 Mg/m3
        density and the 900 kg/h of the competing route are therefore unverified.'
    open:
    - 'Every source that defines the scope is unread: [A] the calcium and titanium hydride doses, 680
      °C and block size (redirect notice only), [B] the 0.20 Mg/m3 low end of the density range (site
      unavailable), [C] the three routes, the doses and the 900 kg/h rate (robots rule). Also unread:
      [E] combustible dust (robots rule) and [F] the hydride classification (host not reachable). Needed:
      readable copies, first of [C], which is openly licensed, and of [B].'
    deferred:
    - Actual metal yield, dross and cutting loss, which are trial values here.
    - Saleable panel dimensions, density tolerance and surface acceptance from a supplier.
    - Hydrogen release profile and metered fuel and electricity, before equipment sizing and hazard review.
---
# Metal foams — closed-cell aluminium panels

**Unreviewed discovery brief** for [#1085](https://github.com/ChemE-as-Code/process-library/issues/1085) under [tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174). No process ID reserved.

**Retain P3.** Select the ALPORAS commercial foam family, cut from batch-cast aluminium blocks. Only Cymat has a reported throughput among the three routes [C] §2. For the screening balance, ALPORAS is preferable because its published additive doses allow estimates of feed demand and hydrogen generation per tonne [A], [C] §2. Current deployment, annual output and a plant balance for the selected density remain **OPEN**. Qualify those before raising discovery priority.

## Product and route choice

Use the low end of the closed-cell ALPORAS range in [B], 0.20 Mg/m³ × 1,000 = **200 kg/m³** (calculated). This is an **ASSUMED** purchasing target within the range in [C]. A distinct supplier grade code, saleable length, width, thickness, density tolerance and surface acceptance criteria are **OPEN**. The block dimensions below precede trimming.

| Forming route | Evidence of scale | Selection rationale |
| --- | --- | --- |
| Calcium-thickened melt with titanium hydride | Shinko Wire batches yielded 450 × 650 × 2,050 mm blocks [A], [C] §2. Throughput **OPEN** | Selected for the screening balance because the additive doses and foaming temperature are tied to a known block size |
| Gas injection into a ceramic-particle suspension | Continuous Cymat production of 900 kg/h of panels, 1.5 m wide and 25–150 mm thick [C] §2 | Only compared route with sourced throughput. That rate alone cannot establish particle and gas inputs per accepted tonne |
| Compact metal and blowing-agent powders, then heat to expand | Commercial panels 625 mm per side and 8–25 mm thick. Brands include Alulight [C] §2. Throughput **OPEN** | Adds powder production and consolidation duties absent from the ingot route |

These are historical observations. Operating status of individual lines is **OPEN**.

## Gate and overlap

Start with solid primary aluminium from `aluminium-1` (manifest summary, cast ingot). Melt and skim, stir in calcium to thicken the bath, disperse titanium hydride in the mould, expand, cool, demould, remove dense skins, saw and inspect. End at bare, saleable panels. Exclude upstream feed manufacture, facing, bonding, packaging and use. [Calcium metal](881-calcium-metal.md) and titanium hydride powder lack matching library processes. Ceramic stabilisers would need separate sourcing for gas injection.

[Aluminium alloys](841-aluminium-alloys.md) covers scrap remelting and casting. Its copper-bearing foundry alloy would require new qualification. [Foamed plastics](1006-foamed-plastics.md) shares board finishing but uses polymer extrusion. [Foams](1007-foams.md) shares block slicing but uses reactive polyurethane chemistry. Neither supplies metal foaming yields.

## Screening balance

**ASSUMED** basis of 1,000 kg accepted panels. All masses below are kg. Use the reported 1.5% Ca and 1.6% TiH₂ [A], [C] §2 as additions on skimmed aluminium (**ASSUMED** denominator for both). Choose round trial losses to test closure. Actual yields are **OPEN**.

| Stream | In | Out | Basis or calculation |
| --- | ---: | ---: | --- |
| Aluminium ingot | 1,020 | | **ASSUMED** |
| Dross | | 20 | **ASSUMED**, aluminium equivalent before additions |
| Calcium stabiliser | 15 | | (1,020 − 20) × 0.015 |
| Titanium hydride | 16 | | (1,020 − 20) × 0.016 |
| Hydrogen evolved | | 0.64 | 16 × 2 / (48 + 2), see below |
| Accepted panels | | 1,000 | Basis |
| Skin, kerf and cutting scrap | | 30.36 | Calculated remainder, 1,031 − 0.64 − 1,000 |
| **Total** | **1,051** | **1,051** | 1,020 + 15 + 16 = 20 + 0.64 + 1,000 + 30.36 |

Calculated residual = 1,051 − 1,051 = **0 kg by construction**. Scrap leaves for external recovery. This dry solid balance neglects oxygen uptake during thickening and skimming and allocates all generated hydrogen to gas, neglecting final pore gas mass (**ASSUMED**). Actual oxide mass, gas retention and vent composition are **OPEN**. The gas row cannot serve as a measured release.

Calculated saleable volume = 1,000 / 200 = **5 m³**. Divide every stream and duty by 5 for 1 m³, e.g. 1,020 / 5 = 204 kg ingot.

## Gas and heat checks

**ASSUMED** complete TiH₂ → Ti + H₂ with rounded molar masses Ti 48 and H₂ 2 kg/kmol. Titanium stays in the solid. With **ASSUMED** dense matrix density 2,700 kg/m³, calculated void fraction = 1 − 200 / 2,700 = 92.6%. At the same density before trimming (**ASSUMED**), calculated pore demand = (1,000 + 30.36) × (1/200 − 1/2,700) = **4.77 m³**.

At 680 °C [A], [C] §2 (680 + 273 ≈ 953 K), **ASSUMED** 100 kPa absolute and ideal gas constant rounded to 8.314 kPa·m³/(kmol·K), calculated gas supply = (16 / 50) × 8.314 × 953 / 100 = **25.35 m³**. Only 4.77 / 25.35 ≈ **19%** would need to occupy pores at expansion. This compares hot gas with cold geometry, ignoring shrinkage and pressure differences. Decomposition timing and escape before freezing could control yield.

**ASSUMED** screening properties for aluminium and inlet conditions: 25 °C feed, 660 °C melting point, mean solid heat capacity 0.90 kJ/(kg·K), fusion heat 397 kJ/kg. Calculated minimum heat into the ingot for complete melting without heat recovery:

1,020 × [0.90 × (660 − 25) + 397] = **987,870 kJ** per tonne of panels.

This excludes superheat, additives, equipment heating, losses, stirring, cooling and cutting. Metered plant fuel and electricity per accepted tonne are **OPEN**.

## Hazards and qualification

Keep water out of molten metal and check charge dryness to prevent steam explosions [D]. Assess combustible fines at powder charging and sawing, including ignition and dust collection hazards [E]. Titanium hydride powder is a flammable solid [F] that releases hydrogen on heating [C] §2. Assess possible hydrogen accumulation above moulds and during cooling. Site-specific ventilation, detection and ignition controls remain **OPEN**. Obtain a site hazard review and measured gas profile before equipment sizing.

To qualify the route, reconcile a batch weigh sheet with oxide pickup, off-gas measurements, density across the block, cut dimensions, rejected panels and utility meters for the same run.

## Source register

- [A] Tania Vodenitcharova, Maizlinda Idris and Mark Hoffman. Experimental and analytical study on the deformation response of closed-cell Al foam panels to local contact damage—Mechanical properties extraction. *Materials Science and Engineering: A* 527 (2010), 6033–6045. [DOI 10.1016/j.msea.2010.06.003](https://doi.org/10.1016/j.msea.2010.06.003), experimental material description, paragraph on Shinko Wire casting. Publisher copyright, factual use only.
- [B] [ECSS structural materials handbook, part 3A](https://escies.org/ftp/ecss.nl/Handbooks/ECSS-E-HB-32-20_Part3A.pdf#page=97), Table 26.3-8, Alporas column. ECSS copyright, factual use only.
- [C] [Review of aluminium foam casting cores](https://www.mdpi.com/2075-4701/10/12/1592), *Metals* 10 (2020), 1592, section 2, paragraphs on gas injection, large blocks and powder compaction. CC BY 4.0, facts only.
- [D] [UK HSE foundry safety](https://www.hse.gov.uk/moltenmetals/safety-topics.htm), molten metal/water explosions. Crown copyright, Open Government Licence except where indicated.
- [E] [OSHA Technical Manual, IV.6](https://www.osha.gov/sites/default/files/otm_secIV_chap6.pdf#page=107), combustible metal dusts and hybrid mixtures. US federal text public domain, third-party material excluded.
- [F] [Sigma-Aldrich safety data sheet for titanium hydride fine powder, product 112384](https://www.sigmaaldrich.com/US/en/sds/mm/1.12384#page=1), section 2, H228. Factual use only.
- Linked library briefs and aluminium manifest, titles and opening summaries. Repository data and designs under CC BY 4.0.
