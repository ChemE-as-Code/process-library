---
stage: design-brief/v1
issue: 1060
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: out-of-taxonomy
family_note: electrical equipment
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: absent
acceptance:
  brief:
    document: 1060-lamps.md
    issue: 1060
    author: codex
  sha256: ef8a9c5ecf8f5ff11da10ca055d4a8c688d69a8db75ebb0259be08f268d8cfdc
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Functional unit sets 1,000 tested, unpackaged lamps, 178 kg per lot or about 5,618 lamps
          per tonne.
      feeds:
        state: present
        evidence: Assembly boundary receives populated LED boards, drivers, bases, heat sinks, optics
          and joining materials. The component table gives masses for 112.75 of 178 g per lamp.
      product_grade_state:
        state: present
        evidence: Product names one dimmable 120 V A19 lamp with a screw base, 12.5 W and 800 lm, delivered
          tested and unpackaged.
      route:
        state: present
        evidence: Product selects assembly from packaged blue LEDs with a separate phosphor-bearing optic.
          The assembly boundary lists four steps.
      boundary:
        state: present
        evidence: Assembly boundary runs from receipt to release of tested lamps. Die, driver, metal and
          optic making, packaging, distribution and use are out.
      assumptions:
        state: present
        evidence: Assumed items are the match between the DOE sample and the order number, the assembly
          sequence, the supplier split and retention of each listed mass.
      comparison:
        state: absent
        evidence: No lamp, line or study is set against the selected case. The producer's 1,749 million
          deliveries cover its whole portfolio and are context only.
      target:
        state: absent
        evidence: The brief ends with electricity and sources. It advises weighing parts before sizing
          feeds, but names no next output.
    consistency:
      confirmed: true
      evidence: Recomputed the 112.7532 g listed mass, 65.2468 g residual, 5,618 lamps per tonne and 1,389
        kWh per lot; all agree. Product, feeds and boundary describe the same lamp.
    sources:
      confirmed: true
      evidence: 'All three sources read. [D]: table 5-9 gives every listed mass (68.2 g heat sink, 11.1
        + 1.0 g phosphor optic, 15 + 2 g board and chip, 5.0, 1.65, 4.0, 0.003 and 0.0002 g metals, 4.5
        + 0.3 g resin and paste), 12 LEDs, 178 g finished lamp and 5.0 MJ of production power, with assembly
        as a separate line; the text describes the 12.5 W EnduraLED as commonly available in the US in
        2012. [P]: order number 40994-6, 12.5 W, 800 lm, 120 V, medium base, dimmable. [S]: 1,749 million
        LED lamps and luminaires delivered by the end of 2018. The match between the sample in [D] and
        the order number in [P] stays the brief''s own labelled assumption.'
    open: []
    deferred:
    - Weigh populated boards, drivers, bases and housings to resolve the 65.2 g per lamp that is unallocated.
    - Metered line electricity, test limits, reject rate and adhesive emissions.
    - Phosphor and optic formulation.
---
# Lamps — assembly of a remote-phosphor LED retrofit

[Issue #1060](https://github.com/ChemE-as-Code/process-library/issues/1060) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Proposed, unreviewed - P3**

## Product and evidence of scale

Use the historical US **Philips EnduraLED 800 Series A19**, order number
40994-6, a dimmable 120 V lamp with a medium screw base, rated at 12.5 W
and 800 lm [P]. DOE reports retail availability in 2012 [D].
Signify reported cumulative deliveries of 1,749 million LED lamps and
luminaires by year-end 2018 [S]. That figure establishes commercial scale
across the producer's portfolio. Output of this specific model and deployment
of the assembly sequence below remain OPEN.

Select a single route, assembly from packaged blue LEDs and a separate
phosphor-bearing optic. DOE provides a mass inventory for this architecture
[D]. Matching its 12.5 W EnduraLED sample to the exact order number in [P]
is **ASSUMED**.

## Functional unit and retained materials

Deliver **1,000 tested, unpackaged lamps** at the assembly gate.
At 178 g each [D], the lot weighs 178 kg. One tonne corresponds to
1,000 / 178 = 5.618 lots or approximately 5,618 lamps.
Multiply each lot mass by 1,000 / 178 for kg per tonne.

The following groups combine DOE's physical quantities [D]. Treating
each listed mass as separately retained in the lamp is **ASSUMED**.
The balance describes product content. Gross purchases and losses are OPEN.

| Component group | g per lamp | kg per 1,000 lamps |
| --- | ---: | ---: |
| Aluminium heat sink | 68.2 | 68.2 |
| Optical shell including 11.1 g plastic and 1.0 g phosphor | 12.1 | 12.1 |
| Wiring board and integrated circuit (15 + 2 g) | 17 | 17 |
| Copper, brass, iron, nickel and chromium combined | 10.6532 | 10.6532 |
| Bonding resin and solder paste (4.5 + 0.3 g) | 4.8 | 4.8 |
| Unallocated residual (178 − 112.7532) | 65.2468 | 65.2468 |
| **Finished lamp** | **178** | **178** |

The residual includes parts specified by count, including 12 LED packages
per lamp (12,000 per lot), inductors and capacitors [D]. Individual masses
and the rest of the split are OPEN. The extra digits preserve the subtraction
only. Weigh the populated boards, base and housing separately before sizing
feeds to avoid counting embedded metals or solder twice.

## Assembly boundary

**ASSUMED** sequence and division of work with suppliers, based on the
components in [D].

1. Receive and inspect populated LED boards, finished drivers, screw bases,
   heat sinks, preformed optics and joining materials.
2. Mount the LED board on the heat sink. Fit the driver and connect its
   input to the base and its output to the board. Solder the connections.
3. Bond the remote optic over the emitters and cure the adhesive.
4. Test electrical function, dimming and light output. Release passing lamps
   and segregate rejects for rework or electronic scrap. Test tolerances,
   reject rate and adhesive emissions are OPEN.

Exclude semiconductor die fabrication, LED packaging, driver electronics
manufacture, metal forming, optic moulding, phosphor synthesis, packaging,
distribution, use and disposal. See [#1073](1073-luminescent-materials.md)
for a candidate upstream phosphor. The actual formulation is OPEN.
The model uses a plastic phosphor host [D]. No glass melting or direct
[quartz sand](https://github.com/ChemE-as-Code/process-library/tree/main/processes/quartz-sand-1)
feed is assigned to assembly.

## Electricity

DOE models 5 MJ of production electricity per lamp [D], equivalent to
5,000 MJ / 3.6 ≈ 1,389 kWh per lot. DOE also models assembly separately.
Metered electricity for the operations above is **OPEN** because the study
does not isolate this supplier split or provide line measurements.
The 12.5 W rating describes operation in service.

## Source register

Publicly accessible sources. Use factual observations and original calculations
only. No redistribution rights assumed for the publications.

- [D] [US DOE, LED life-cycle assessment, Part 2](https://www.energy.gov/sites/prod/files/2015/10/f27/2012_led_lca-pt2_0.pdf),
  table 5-9 and preceding EnduraLED description. Physical lamp quantities
  and production power input only. No licensed database records or results used.
- [P] [Philips, EnduraLED 800 Series A19](https://assets.1000bulbs.com/pdf/Philips-EnduraLEDA19Dimm800S-%20Brochure.pdf),
  p. 2, ordering row 40994-6 and light output footnote. Manufacturer
  publication, product identification and market specifications only.
- [S] [Signify, Annual Report 2018](https://www.signify.com/static/2018/signify-annual-report-2018.pdf),
  p. 13, Brighter Lives, Better World progress against the two billion
  delivery target. Company publication, delivery figure only.
