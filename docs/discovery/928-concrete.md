# Concrete — C30/37 ready-mix

Discovery only, issue #928 (P3). The commercial target is HM Beton mix
405, strength class **C30/37**, exposure classes **XC4, XD1, XF1 and XA1**,
consistency F3 and maximum grain size 16 mm [1]. The functional unit is
**1 m³ of fresh concrete discharged from the truck at the customer's site**,
ASSUMED 2,340 kg at 2,340 kg/m³ [5]. The supplier lists the grade. Its
recipe, fresh density and production equipment remain unverified.

## Route evidence and selection

- **Central ready-mix.** A fixed mixer completes mixing before loading an
  agitator truck. NRMCA reports central mixers at about 20% of US plants
  and drum capacities up to 12 yd³ per batch [2].
- **Truck ready-mix.** The plant weighs the ingredients and the truck drum
  mixes them. More than 85% of plants in a separate NRMCA participant
  survey used this route [3]. Typical mixer trucks hold 9–11 yd³ [2].
  The two plant shares have different sampling bases.
- **Precast.** Factory casting and curing deliver shaped units. Crossrail
  used industrial production on a scale of 250,000 tunnel segments across
  the project [4]. A segment would need its own geometry, reinforcement
  and performance basis.

Select **central ready-mix** because mixing power and batch yield can be
measured together before dispatch. The deployment evidence establishes
commercial routes independently of the specific grade.

## Boundary and library overlap

Start at the **concrete plant gate**, downstream of cement manufacture.
Receive cement into silos and segregate sand and stone in bins. Correct
batch water for aggregate moisture, weigh solids, meter water and any
admixture, mix, load and deliver under agitation [2]. Include truck return
travel. Exclude inbound freight, cement, aggregate and admixture production,
site pumping, placing, curing and use.

ASSUMED return handling sends rejected concrete to aggregate recovery.
Collect mixer and truck washings with the remaining slurry, settle solids
and meter clarified water back to batching where quality permits. Track
recovered aggregate, sludge and purge separately. Count only accepted
discharge as product.

- `cement-clinker-1` covers kiln production. `cement-1` is a finish-grinding
  proposal for CEM I [6]. The screening mix instead needs CEM II/A-LL.
- `lci/open/cement-concrete.yaml` already screens aggregates, binders,
  ready-mix and precast products [5]. Its climate-only `concrete-c30-37`
  includes inbound haulage and omits site delivery. Use constituent inputs
  to build a plant balance. Adding the whole activity would duplicate
  batching and materials.
- `quartz-sand-1` produces industrial silica sand. Verify grading before
  considering it for concrete. `hydrated-lime-1` supplies a separate binder
  absent from this mix [6]. Fly ash, ground granulated blast-furnace slag,
  silica fume and calcined clay have screening activities [5] but lack
  dedicated foreground supply models here.
- Use `water-tap` for make-up screening. Check purge chemistry and solids
  removal before applying `wastewater-treatment` or the activated-sludge
  service in `utility-wwtp` [7].

## Screening batch per cubic metre

ASSUMED from [5], with the entire sand/gravel fraction assigned to fine
sand and crushed limestone to coarse stone for this calculation. Assume
saturated surface-dry aggregates, zero admixture and no loss or return
for the single accepted batch. This does not establish exposure compliance.

| Feed | kg/m³ |
| --- | ---: |
| CEM II/A-LL | 340 |
| Effective water | 170 |
| Fine sand | 915 |
| Coarse stone | 915 |
| Admixture | 0 |

Water/cement = 170/340 = **0.50** by mass. Batching and mixing electricity
is ASSUMED **3 kWh/m³** and mixing water **0.170 m³/m³** [5], excluding
wash demand. The fresh density follows from assumed unit yield.

**Mass residual** = (340 + 170 + 915 + 915 + 0) − 2,340 = **0 kg/m³**.
This checks arithmetic only. Plant closure needs measured returns and wash flows.

## Open questions by tier

- **Tier 1** — Obtain a producer batch ticket, exposure declaration, fresh
  density, accepted annual volume, metered electricity, net water including
  washing and delivery fuel per accepted m³.
- **Tier 2** — Reconcile batch size, cycle time, aggregate moisture, air,
  admixture dose, wash recycle, return fraction, purge and sludge mass.
  Check slump retention and strength against delivery time and test results.
- **Tier 3** — Validate seasonal operating records, peak dispatch capacity,
  mixer sizing and wash system performance against plant measurements.

## Source register

1. [HM Beton transport concrete price list](https://www.hm-beton.de/files/media/download/HM_Beton_Preisliste_AGBMai2026.pdf#page=2), effective 4 May 2026, PDF p. 2, mix 405.
2. [NRMCA, About Concrete](https://www.nrmca.org/about-nrmca/about-concrete/), mixing methods A and C, tilting drum paragraph and Delivery of Ready Mixed Concrete, truck capacity paragraph.
3. [NRMCA, EPD 10080](https://www.nrmca.org/wp-content/uploads/2020/02/EPD10080.pdf#page=3), Description of Industry, participant survey paragraph (plant types only).
4. [The Construction Index, Crossrail tunnel segment production completed](https://www.theconstructionindex.co.uk/news/view/crossrail-tunnel-segment-production-completed), 23 July 2014, opening paragraph.
5. Repository, `lci/open/cement-concrete.yaml`, method header and inputs under `concrete-c30-37`. See also `concrete-precast-element`, `fly-ash`, `slag-ggbs`, `silica-fume` and `metakaolin-calcined-clay`.
6. Repository, `processes/cement-1/README.md`, opening proposal and the title and summary in `processes/<id>/process.yaml` for `cement-clinker-1`, `quartz-sand-1` and `hydrated-lime-1`.
7. Repository, `lci/open/water.yaml` (`water-tap`), `lci/open/wastewater-treatment.yaml` (`wastewater-treatment`) and `processes/utility-wwtp/process.yaml`, header.
