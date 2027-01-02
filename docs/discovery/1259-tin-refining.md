---
stage: design-brief/v1
issue: 1259
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: out-of-taxonomy
family_note: nonferrous metallurgy
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Thermal refining of crude tin

Discovery brief for #1259. **Unreviewed. Maturity is not assessed.**

## Product and route choice

Deliver **1,000 kg of cast refined tin ingot** (issue basis). Screen against
the LME minimum of 99.85 wt% Sn [L]. Meeting that floor alone cannot establish
contract compliance. Start with cold crude metal at the refinery and end at
ingot and segregated skims. At the crude metal split in
[primary tin #801](801-primary-tin.md), take this branch instead of casting
anodes for sulfide electrorefining. Count smelting once.

For an Fe–Cu feed, remelt, separate iron-rich solids by controlled cooling
(liquation), drain the tin, then stir elemental sulfur into the melt and skim
the copper sulfide before casting [U, E]. No oxidative polishing is modelled.
Check residual sulfur and oxide inclusions before accepting this shortcut.
For appreciable Pb or Bi prefer evaluating electrorefining [U], accepting
cell power and slime handling in exchange for deeper separation [E].
For As or Sb, aluminium treatment [U] adds a hazardous residue stream.
**OPEN** — industrial refinery confirmed to use this sequence, feed limits,
and any need for vacuum distillation on Pb/Bi-bearing lots. None of these
additional treatments is credited here.

## Screening balance

**ASSUMED** dry crude assay by mass is 99.50% Sn, 0.20% Fe and 0.30% Cu
(*calculated* sum 100%). Other elements are excluded from this test case.
**ASSUMED** ingot retains 0.05 kg Fe and 0.45 kg Cu, with no other impurities.
**ASSUMED** all removed Fe leaves as FeSn₂. Entrained Sn adds 0.50 kg
to the iron skim and 0.45 kg to the copper skim (trial assumptions).

*Calculated* ingot Sn is 1,000 − 0.05 − 0.45 = 999.50 kg (99.95%).
Using atomic weights [A], FeSn₂ binds r = 2 × 118.71/55.845 ≈ 4.25141 kg
Sn per kg Fe. For M kg crude, the iron skim takes 0.002M − 0.05 kg Fe.
Solve the Sn balance including the Fe in the additional crude feed.

- 0.995M = 999.50 + r(0.002M − 0.05) + 0.50 + 0.45.
- M = (1000.45 − 0.05r)/(0.995 − 0.002r) ≈ 1013.928 kg.
- Iron skim Sn = 8.408680 kg bound + 0.50 kg entrained = 8.908680 kg.

**ASSUMED** selective reaction 2Cu + S → Cu₂S with zero excess.
Minimum S = (0.003M − 0.45) × 32.06/(2 × 63.546) ≈ *calculated* 0.653799 kg.
Actual excess, sulfur oxidation and carryover are **OPEN**.

All masses below are *calculated* kg per functional unit using those splits.
Error is combined input less all outputs, evaluated before rounding.

| Element | Crude | Reagent | Ingot | Iron skim | Copper skim | Error |
|---|---:|---:|---:|---:|---:|---:|
| Sn | 1008.858680 | 0 | 999.50 | 8.908680 | 0.45 | 0 |
| Fe | 2.027857 | 0 | 0.05 | 1.977857 | 0 | 0 |
| Cu | 3.041785 | 0 | 0.45 | 0 | 2.591785 | 0 |
| S | 0 | 0.653799 | 0 | 0 | 0.653799 | 0 |
| Total | 1013.928321 | 0.653799 | 1000 | 10.886536 | 3.695584 | 0 |

Send both skims to separate recovery assessment without recycle credit.
Closure follows from the imposed splits and does not validate selectivity.

- **ASSUMED** doubling Cu to 0.60% at unchanged Fe leaves *calculated*
  99.20% Sn. With fixed ingot and entrainment, substituting 0.992 for
  0.995 gives 1017.021 kg crude and 8.435 kg bound Sn. Minimum S rises
  to (1017.021 × 0.006 − 0.45) × 32.06/127.092 ≈ 1.426 kg.
- **ASSUMED** doubling total Sn in each skim at base assay raises *calculated*
  crude demand to (999.50 + 2 × 9.358680)/0.995 ≈ 1023.334 kg.
  Only r(0.002 × 1023.334 − 0.05) ≈ 8.489 kg Sn is bound in FeSn₂.
  The remaining 9.328 kg in the iron skim represents entrainment.
  Recheck entrainment independently when more sulfide forms.

## Remelt heat

Use pure Sn melting at 232 °C and fusion heat 59 kJ/kg [T].
**ASSUMED** cold charge at 25 °C and constant mean solid heat capacity
0.23 kJ/(kg K) for screening. Theoretical Sn heat is *calculated*
1008.858680 × [0.23 × (232 − 25) + 59]/1000 ≈ 107.55 MJ.
At **ASSUMED** 50% heat transfer efficiency, *calculated* remelt input
is 215.11 MJ (0.215 GJ), including 107.55 MJ of losses before rounding.
Both the original 0.214 GJ estimate and this revision fall within the
0.2–0.4 GJ/t range for oil- or gas-fired melting furnaces [E, p. 58]
on the one-tonne ingot basis.

Liquation uses **7–18 GJ of fuel per tonne of tin** [E, p. 57].
The remelt estimate stops at fusion. Holding the bath during separation
and continued furnace heat losses can account for a much higher fuel
demand. Use the liquation range for the overall operation and do not
add remelt input again unless separate metering establishes distinct duties.
Do not apply cold remelt duty to hot transfer.

**OPEN** — site-specific fuel split between melting, holding and losses,
impurity heating, alloy phase effects, superheat, reaction heat and casting utilities.

## Downstream products

These **ASSUMED** route sketches use atom-balanced ideal reactions for scope
only. Each needs independent yield and utility evidence.

| Product | Feed | Conversion | Separate entry? |
|---|---|---|---|
| Solder | Sn and Pb | Melt, mix and cast without a net reaction | Yes, by alloy grade |
| Tin dioxide | Tin and oxygen | Oxidise and finish powder, Sn + O₂ → SnO₂ | Yes, distinguish SnO |
| Tin chlorides | Tin and chlorine or SnCl₄ | Sn + 2Cl₂ → SnCl₄ or Sn + SnCl₄ → 2SnCl₂ | Yes, separate oxidation states |
| Tin(II) sulfate | SnO and sulfuric acid | Dissolve and crystallise, SnO + H₂SO₄ → SnSO₄ + H₂O | Yes, specify hydration |

Inorganic chlorides belong on this side of the interface with
[organotin #1703](1703-organotin-compounds.md). Organotin synthesis is outside the gate.

## Exposure and containment

Exclude wet charge and tools from molten metal to prevent explosive water
contact [H]. Capture metal fume at melting, skimming and pouring. Lead exposure [N] falls
outside the model assay. The source for inorganic arsenic exposure remains
**OPEN** (OSHA returned HTTP 403).
Proposed checks include feed screening and air and settled dust monitoring. Segregate arsenic-bearing
aluminium dross under dry containment. Moisture contacting aluminium arsenide
can release highly toxic arsine [U]. Many smelters use sodium instead of
aluminium for As removal to avoid this arsine hazard [U, p. 137].
Require a dedicated residue handling
and gas detection review before considering that branch.

## Library fit and recommendation

Checked local main at `ff8a71556` for the activities below. The linked
discovery pages are on the issue branch.

- `lci/open/consumables-w7.yaml` — `tin` covers mixed primary and secondary
  supply. A sourced crude-to-ingot module could replace the refining portion
  of a reconstructed primary chain. Replace the aggregate proxy only after
  adding upstream burdens, secondary production and documented market weights.
- `lci/open/metals-alloys.yaml` — `solder-tin-lead` consumes `tin`. Retain
  lead supply and alloy production.
- `lci/open/steel-routes.yaml` — `tinplate` consumes `tin`. Retain steel
  production and coating.

Keep at discovery priority P3 (issue). Before Tier 1/2, close the **OPEN**
items above and obtain paired batch assays including trace limits, weighed
dross and recovery returns, verified phase chemistry, reagent logs, metered
fuel and electricity, captured dust and stack measurements, waste destinations
and an allocation basis for recovered metals.

## Source register

Facts only. No redistribution rights assumed for copyrighted publications.

| Key and locator | Terms |
|---|---|
| U — [UNIDO sectoral study 30](https://downloads.unido.org/ot/48/18/4818567/15001-20000_16277.pdf#page=148), §7.2.5 | UNIDO copyright |
| E — [UNIDO energy study](https://downloads.unido.org/ot/48/10/4810607/10001-15000_14015.pdf#page=68), §2.3.4 pp. 57–58, via #801 | UNIDO copyright |
| L — [LME tin futures](https://www.lme.com/Metals/Non-ferrous/LME-Tin/Contract-specifications), quality clause, via #801 | LME copyright |
| A — [CIAAW abridged weights](https://ciaaw.org/abridged-atomic-weights.htm), Fe, Sn, Cu and S rows | No open licence assumed |
| T — [tec-science fusion heat](https://www.tec-science.com/thermodynamics/heat/specific-heat-of-fusion-and-heat-of-solidification-latent-heat/), tin row | Site copyright |
| H — [HSE safety topics](https://www.hse.gov.uk/moltenmetals/safety-topics.htm), molten metal/water explosions | Crown copyright |
| N — [NIOSH lead exposure](https://www.cdc.gov/niosh/lead/risk-factors/index.html), heating metal and dust | US federal work, public domain |
| **OPEN** — [OSHA arsenic](https://www.osha.gov/arsenic), inorganic arsenic exposure | Access refused (HTTP 403) with the project User-Agent. Page unread. |
