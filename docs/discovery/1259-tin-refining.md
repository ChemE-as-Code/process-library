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
**ASSUMED** tin reporting to the iron and copper skims is respectively
5.00 and 0.45 kg, including bound and entrained metal. These are trial splits,
not measured recoveries.

*Calculated* ingot Sn is 1,000 − 0.05 − 0.45 = 999.50 kg (99.95%).
Crude required is (999.50 + 5.00 + 0.45)/0.995 = 1,010 kg.
Multiply crude by assay and assign each impurity above its ingot allowance
to its corresponding skim. **ASSUMED** selective reaction 2Cu + S → Cu₂S
with zero excess for a stoichiometric minimum. Using atomic weights [A],
S = (3.03 − 0.45) × 32.06/(2 × 63.546) = *calculated* 0.650826 kg.
Actual excess, sulfur oxidation and carryover are **OPEN**.

All masses below are *calculated* kg per functional unit using those splits.
Error is combined input less all outputs, evaluated before rounding.

| Element | Crude | Reagent | Ingot | Iron skim | Copper skim | Error |
|---|---:|---:|---:|---:|---:|---:|
| Sn | 1004.95 | 0 | 999.50 | 5.00 | 0.45 | 0 |
| Fe | 2.02 | 0 | 0.05 | 1.97 | 0 | 0 |
| Cu | 3.03 | 0 | 0.45 | 0 | 2.58 | 0 |
| S | 0 | 0.650826 | 0 | 0 | 0.650826 | 0 |
| Total | 1010 | 0.650826 | 1000 | 6.97 | 3.680826 | 0 |

Send both skims to separate recovery assessment without recycle credit.
Closure follows from the imposed splits and does not validate selectivity.

- **ASSUMED** doubling Cu to 0.60% at unchanged Fe leaves *calculated*
  99.20% Sn. Fixed ingot and tin losses require 1004.95/0.992 = 1013.054 kg
  crude and (1013.054 × 0.006 − 0.45) × 32.06/127.092 ≈ 1.420 kg S.
- **ASSUMED** doubling both tin losses at base assay raises *calculated*
  crude demand to (999.50 + 2 × 5.45)/0.995 = 1015.477 kg.
  Recheck entrainment independently when more sulfide forms.

## Remelt heat

Use pure Sn melting at 232 °C and fusion heat 59 kJ/kg [T].
**ASSUMED** cold charge at 25 °C and constant mean solid heat capacity
0.23 kJ/(kg K) for screening. Theoretical Sn heat is *calculated*
1004.95 × [0.23 × (232 − 25) + 59]/1000 = 107.14 MJ.
At **ASSUMED** 50% heat transfer efficiency, remelt input is *calculated*
107.14/0.50 = 214.28 MJ, including 214.28 − 107.14 = 107.14 MJ losses.
Impurity heating, alloy phase effects, superheat, reaction heat, holding and
casting utilities remain **OPEN**. Do not apply cold remelt duty to hot transfer.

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
contact [H]. Capture metal fume at melting, skimming and pouring. Screen real
lots and monitor air and settled dust for lead and inorganic arsenic [N, O],
even though both are absent from the model. Segregate arsenic-bearing
aluminium dross under dry containment. Moisture contacting aluminium arsenide
can release highly toxic arsine [U]. Require a dedicated residue handling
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
| A — [CIAAW abridged weights](https://ciaaw.org/abridged-atomic-weights.htm), Cu and S rows | No open licence assumed |
| T — [tec-science fusion heat](https://www.tec-science.com/thermodynamics/heat/specific-heat-of-fusion-and-heat-of-solidification-latent-heat/), tin row | Site copyright |
| H — [HSE safety topics](https://www.hse.gov.uk/moltenmetals/safety-topics.htm), molten metal/water explosions | Crown copyright |
| N — [NIOSH lead exposure](https://www.cdc.gov/niosh/lead/risk-factors/index.html), heating metal and dust | US federal work, public domain |
| O — [OSHA arsenic](https://www.osha.gov/arsenic), overview | US federal work, public domain |
