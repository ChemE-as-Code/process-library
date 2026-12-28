# Bioprocess medium preparation, sterilisation and cleaning

[Issue #1460](https://github.com/ChemE-as-Code/process-library/issues/1460) proposes
`bioprocess-medium-cip-sip-1` as a candidate. The name remains unreserved.

## Proposed service and basis

Keep the accounting block in each consuming entry for now. A dedicated train owns its
turnaround and the mix of disposable and reusable equipment determines which services
it needs. A standalone product folder would obscure that link. Reconsider a shared
`utility-*` entry under #45 and #674 once two consumers can specify comparable services
without duplicating their existing flows. The parent discovery work (#306), class and
source records (#873, #825) and potential users (#572, #1406, #1405, #923, #1269)
are cross-references from the issue. Their live scopes remain to be confirmed.
Core #457 concerns step calculations. No child is proposed.

Report **one consuming batch**, with separate counts for each cleaning in place (CIP)
and sterilisation in place (SIP) cycle. Also report delivered liquid volume so readers
can derive intensity per cubic metre without assuming cleaning scales with volume.
Capacity, batches per year, site, geography and utility mix remain **OPEN**.

- Include substrate conditioning, water and nutrient salt dosing and mixing. Receive
  aqueous feeds and solids at the battery limit. Deliver treated liquid medium at
  the consumer interface. Recipe, grades, inlet states, delivery temperature, pressure,
  composition limits and acceptance specification are **OPEN**.
- Use in-vessel batch heating as the reference for accounting because one batch can
  be reconciled directly with the train's utility meters. Compare continuous heating,
  holding and regenerative cooling on the same delivered basis. Include warming and
  cooling transients, startup losses and trim cooling. Report loss of each sensitive
  component separately from discarded liquid. A change in composition need not
  produce a drain flow. Liquid filtration is a distinct alternative for sensitive feeds.
- Include inlet and exhaust gas filtration, clean-steam SIP of vessels, lines and gas
  filters, and the CIP skid with solution tanks, heater, supply and return circuits,
  spray devices and return monitoring. Assign shared heating once if vessel and
  medium treatment coincide. Exclude gas compression, production and seed vessels
  themselves, cultivation and downstream recovery.
- Meter purified water or water for injection (WFI), clean steam, ordinary steam,
  cooling water, electricity, caustic and acid separately. Distinguish returned
  condensate, recovered solutions and wastewater. Generation of pharmaceutical
  water and clean steam needs its own sourced boundary.

## Overlap and ownership

Repository search of `coverage.yaml` and `lci/open/` found no equivalent combined
service. Water, steam and wastewater backgrounds cover individual exchanges.
`water-softening-1` and `demineralised-water-1` address water conditioning without
establishing pharmaceutical quality. `utility-steam-ng-boiler` can represent ordinary
heat supply only. Match cooling loads by temperature to `utility-cooling-tower` or
`utility-chiller`. Send compatible effluent to `utility-wwtp` only after confirming
composition, pretreatment requirements and acceptance. Avoid charging both delivered
utilities and their upstream fuel or power.

**Penicillin G.** In `processes/penicillin-g-1/`, `process/flowsheet.yaml` already
includes medium preparation, net steam heating after regeneration (ASSUMED 286 kW),
mixing and transfer power (ASSUMED 60 kW), and both gas filter boundaries.
`DESIGN.md` records cleaning and SIP in turnaround and describes the skid in D-055
with ASSUMED annual estimates of 143 t NaOH and 70 t nitric acid. These are comparison
points only. There is no separate CIP or SIP duty identified in the flowsheet and
neither `lca/lca.yaml` nor `lca/mappings.yaml` exists. The LCA README and factors file
do not establish a per-batch booking.

**Monoclonal antibody.** In `processes/monoclonal-antibody-1/lca/`, `lca.yaml`
and `mappings.yaml` distinguish purchased WFI (shared deionised-water proxy omits
extra generation energy), LP steam for warming, and caustic for pH and buffer duties.
The hardware cleaning and SIP exclusion leaves rinses, cleaning reagents and clean
steam unquantified. Existing `per_batch` amounts in kg are bioreactor bags 12,
mixers and bags 25, depth and sterilising filters 8, Protein A resin 1.4,
polishing resins 0.53 and membranes 3. The aggregate liquid filter allowance
does not establish gas filter replacement. The mappings include filter plastic
and disposal. Preserve those charges.

Under `CONTRIBUTING.md` (A batch process) and [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md),
multiply cycle demand by cycles per batch. For cleaning, rinses and purges absent
from the flowsheet use `per_batch` consumables. For represented streams use batch
amount times annual batches divided by operating hours and omit the duplicate consumable.

## Calculated utility checks

All inputs here are **ASSUMED** round numbers for checking inventory arithmetic.
They imply no treatment efficacy or operating schedule.

- **Calculated heat.** For one 1,000 kg liquid batch with mean heat capacity
  4 kJ/(kg K) and a 100 K rise to the assumed thermal target, sensible heat is
  1,000 × 4 × 100 = 400,000 kJ. Add 20 MJ integrated holding loss separately.
  At 2 MJ/kg delivered by indirect clean steam the equivalent is 200 kg for
  heating plus 10 kg for holding, or 420 MJ and 210 kg total. This excludes
  equipment heat capacity and separate SIP. With continuous recovery of 60% of
  sensible heat, the credit is 240 MJ. Keeping the same illustrative loss gives
  160 + 20 = 180 MJ or 90 kg steam equivalent. Apply the credit once.
- **Calculated CIP purchases.** Assume one cycle per batch, one fresh fill each
  of two 1 m³ solution tanks and two 1 m³ rinse fills. At 1,000 kg/m³ throughout,
  gross liquid is 4,000 kg. Assume purchase records allocate 10 kg active NaOH
  and 5 kg active acid per respective fill. On a pure-equivalent basis water is
  4,000 − 10 − 5 = 3,985 kg including reagent carrier water. Deduct carrier water
  from separate water purchases. No reuse is assumed. Recirculation is internal.

## Evidence and next decision

The following Ullmann references are discovery pointers only. Read status and
pagination come from #1460 and its author comment. No publisher full text was
independently reviewed here. Retain citations and original scope notes only,
with no reuse of publisher text, illustrations, tables or numerical inputs.

- [Biochemical Engineering 1. Requirements and Processes](https://doi.org/10.1002/14356007.b04_381.pub2),
  pub2, 41 pp. Issue author read production and process sections. See §2.2
  pp. 7–10 for sterilisation, §2.3 pp. 10–13 for cleaning and §3.1 pp. 25–28
  for preparation and SIP boundaries.
- [Biotechnology, 3. Cultivation of Microorganisms](https://doi.org/10.1002/14356007.n04_n03.pub2),
  pub2, 27 pp. Author reports full read. See §3 pp. 5–7 for medium constituents,
  §5.1 p. 13 for CIP and §5.2 pp. 13–15 for alternatives and component loss.
- [Biochemical Engineering 2. Materials and System Components](https://doi.org/10.1002/14356007.w04_w03)
  is unread. Edition, sections and pages remain **OPEN**.

Ask the library owner to confirm placement, basis and reference mode before a
bounded inventory comparison against an openly documented facility. No independent
metered benchmark is established here. Seek matched batch volumes, cycle counts,
utility totals, component losses and discharge analyses. **OPEN** items include
kinetics, conductivity and total organic carbon endpoints, cycle times, filter
change-outs, materials, hazards, properties and recovery splits. No reaction,
catalyst or phase-equilibrium model is proposed. This brief does not authorise
a flowsheet or 3D work.
