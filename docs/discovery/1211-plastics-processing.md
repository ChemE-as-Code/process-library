# Plastics processing · injection-moulded polypropylene storage-box lids

[Issue #1211](https://github.com/ChemE-as-Code/process-library/issues/1211) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed discovery brief · P3 · no process ID reserved** · calculation maturity *not
assessed*. There is no process folder or coverage entry. Site, commercial capacity and geography
are **OPEN**. Deployment of this grade on this part and line is **unverified**.

Numbers in parentheses refer to the source register. **ASSUMED** scenarios test sensitivity.
*Calculated* results are screening quantities. **OPEN** denotes missing evidence.

## Product and route

Take dry, unfilled polypropylene (PP) homopolymer pellets, reference grade Moplen HP500N,
a general injection grade (1). The **ASSUMED** product is an uncoloured, single-piece
snap-on lid for a non-food storage box. Count **1 kg of accepted, degated lids** at inspection.
The box itself is a separate product. Fit, warpage and latch durability limits remain **OPEN**.

Choose hydraulic injection moulding with a cold runner. A cavity defines both the thin panel
and the local snap features in one cycle. Film or pipe extrusion gives a continuous section
that would need further forming and cutting. Blow moulding suits hollow bodies and would
require trimming to obtain an open panel. Thermoset compression moulding changes the feed
chemistry and leaves cured flash that cannot return through this melt loop.

## Where the inventory starts and stops

The POL BREF (2) describes the upstream polymer industry. The library currently stops short
of a standalone plastics converting entry. `polypropylene-1` is the candidate upstream link,
subject to matching the grade and additive package. Other potential feeds for separate
converting cases include `polyethylene-1` for film, `pvc-1` after compounding for pipe,
and `polystyrene-1`, `pmma-1` or `polyamide-6-1` for mouldings. Each needs its own grade,
conditioning and yield checks.

| Cut | Inside the converter | Outside |
| --- | --- | --- |
| Feed at line bins | Meter fresh pellets, any concentrate and segregated regrind | Resin and additive manufacture, inbound freight |
| Cell | Plasticise, clamp, fill, hold, cool and eject, including start-up and allocated utility electricity | Press and tooling manufacture, building services |
| Inspection | Degate, check lids, granulate clean runners and return to bin | Packaging, distribution, use and end of life |
| Waste at collection bin | Weigh purges, rejects and grinding losses | External recovery or disposal, with no avoided-resin credit here |

## Campaign balance

**ASSUMED** one press, one cavity, 100 g lid and 10 g combined sprue and runner per
30 s production cycle. Run 1,000 successful cycles per campaign plus 2 kg of segregated
start-up purge. Assume no other rejects, emissions or grinder loss and unchanged regrind
stock between campaigns. This gives *calculated* 12 kg/h accepted during steady production,
100 kg accepted per campaign and 112 kg through the barrel including purge.

| Stream | Calculated kg/kg accepted | Evidence still OPEN |
| --- | ---: | --- |
| Cold feed system scrap | 10 / 100 = 0.10 | Weigh sprue and runners separately by tool |
| Start-up waste | 2 / 100 = 0.02 | Purge mass per start and starts per campaign |
| Internal return | 0.10 | Recoverable fraction, fines and permitted repeat passes |
| Fresh grade | 1.12 − 0.10 = 1.02 | Check receipts against bin stock change |

Full runner recovery gives **8.93% regrind** of campaign barrel feed (10 / 112),
or 9.09% during production if purge uses only virgin PP. For a returned fraction
`r` of runner mass, fresh input is `1.12 − 0.10 × r` and exported scrap is
`0.12 − 0.10 × r` kg/kg. At zero return both rise by 0.10 while barrel throughput stays
fixed. Halving the run length at unchanged start loss doubles purge per kg to 0.04.
No grade-specific public return limit or measured scrap split was established.
Qualify repeated melt histories against latch performance before assuming full recovery.

**ASSUMED** zero added masterbatch and zero separate additives. Any supplier stabilisers
travel with the purchased grade. For a uniformly coloured variant at **ASSUMED** 2% concentrate
in fresh blend, full return and identical purge composition, buy 0.0204 kg concentrate
and 0.9996 kg base grade per kg accepted. Returned colour is already in the blend.

## Electricity per kg of accepted lids

Plastics Ireland (3) reports a hydraulic machine benchmark of **1.2–2.2 kWh/kg**
and a ten-company survey mean of 2.95 kWh/kg. These are different comparisons.
Measurements across thermoplastics (4) show why throughput and machine choice matter.
No metered HP500N lid campaign was identified.

**ASSUMED** apply the benchmark to gross barrel mass, including purge, with auxiliaries
metered separately. Verify the original mass denominator and meter coverage before using
this proxy. The press meter includes barrel heaters, screw drive, injection, holding,
clamping and ejection. Their individual shares are **OPEN**.

| Electricity | Calculation per campaign divided by 100 kg accepted | kWh/kg accepted |
| --- | --- | ---: |
| Press | 112 × (1.2 to 2.2) / 100 | 1.344–2.464 |
| Chiller and circulation pumps | ASSUMED 12 kWh / 100 | 0.120 |
| Compressed air | ASSUMED 2 kWh allocated compressor draw / 100 | 0.020 |
| Granulator | ASSUMED 1 kWh / 100 | 0.010 |
| Dryer | ASSUMED bypass for dry PP under normal handling (5) | 0 |

**Calculated cell electricity is 1.494–2.614 kWh/kg accepted** with fixed illustrative
auxiliary loads. Only press intensity varies in this interval. Dryer thermal duty is
also zero in this case. Wet return or condensation requires a new moisture balance and
dryer meter reading. Cooling heat removed is distinct from the electricity counted above.
Utility loads, idle and warm-up electricity beyond the throughput proxy, and the actual
range at campaign scale remain **OPEN**.

## Decision and next deliverable

Prefer a family organised by route, starting with **one** grade and part under one future
process ID. First obtain one publishable campaign worksheet with paired press and auxiliary
meter readings from cold start to shutdown, cycle counts, accepted mass, weighed scrap by
cause and opening and closing bin weights. Reconcile fresh feed against accepted output,
stock change and exports, then compare zero return with a fit-tested return blend on the
same tool. Keep P3 until those data and deployment evidence are available.

## Source register

Each link is publicly readable. Reuse is limited to the facts indicated in our own words.

1. LyondellBasell, [Moplen HP500N](https://www.lyondellbasell.com/en/polymers/p/Moplen-HP500N/e8c2d3bb-d271-459f-a439-629a5d85a7da),
   product overview. Grade identity and application only.
2. European Commission JRC, [Production of Polymers](https://bureau-industrial-transformation.jrc.ec.europa.eu/index.php/reference/production-polymers),
   POL BREF, August 2007, scope summary. Upstream boundary only.
3. Plastics Ireland with SEI support, [Irish injection moulding study](https://www.leanbusinessireland.ie/includes/documents/Injection%2BMoulding%2BStudy.pdf),
   discussion of Figure 2 and hydraulic drives near Figure 4. Survey statistic and benchmark endpoints only.
4. MDPI, *Materials* 11 (2018), [injection moulding electricity study](https://www.mdpi.com/1996-1944/11/9/1740),
   discussion of 36 measurements. Throughput trend only. No database values or impact results used.
5. INEOS, [Polypropylene processing guide](https://ifl.ineos.com/globalassets/ineos-group/businesses/ineos-olefins-and-polymers-usa/products/technical-information--patents/ineos_polypropylene_processing_guide.pdf),
   injection moulding, p. 8. General pre-drying guidance only.

All four Ullmann records in #1211 (thermoplastics, machining and finishing, general processing
and thermosets) and Kirk-Othmer’s plastics processing record are reading pointers only.
No values, prose, tables or figures were taken from them.
