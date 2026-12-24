# 0048. Chilled water is a treatment entry with the chiller's operating range; a shared entry may state a range

- **Status:** Proposed, 2026-12-12
- **Deciders:** the owner (asked to close the chilled-water gap library-wide); drafted by an agent
- **Scope:** the LCI pipeline (`scripts/build_lci.py`: `Linker.range_refusal`,
  `Linker.refuse_range`, `Linker.resolve`), the shared mappings `lci/mappings.yaml` and their
  schema `schemas/lci-mappings.schema.json` (`technosphere.<id>.carrier`)

## Context

38 exchanges of 35 plants named the registry utility `chilled-water` and were reported gaps:
the shared mappings had no entry for it (`lci/mappings.yaml` listed it among the utilities without
one). Every one of them is an **output**: heat the plant gives to a chilled-water or brine
circuit, in kWh, as heat rejected to cooling water is (`product:CHW`, `product:BRINE`,
`product:REF`, ...). The library's chiller, `processes/utility-chiller`, makes the matching
product: `product:cold`, kWh of cold delivered as chilled water at 6 degC, with the carrier
`{kind: cold, temperature: 6}`. Its DESIGN.md D-008 already noted that linking the consumers
needs a shared treatment entry for chilled water.

Two points decided the form:

1. **Direction (ADR 0042).** An output links only to a treatment entry. Heat to chilled water is
   a service the plant buys for its heat, exactly as heat to cooling water is (`cooling-water`
   is a treatment entry): the consumer's output becomes a positive input of the chiller's
   service. So `chilled-water` is a treatment entry, not a supply; nothing is booked as bought in.
2. **Level.** The consumers' carriers range from 10 degC down to -30 degC: 6 at 6 degC or
   warmer, 13 chilled waters at 0 to 5 degC and 19 brines at -10 to -30 degC. The Atlas link to
   the chiller already refuses a need below its 6 degC (`carrier_refusal`), but only for the
   Atlas alternative: a refused exchange "keeps the background", and the background entry has
   no range. A background proxy built from a 6 degC chiller would then serve a -30 degC brine at
   the 6 degC chiller's electricity, understating it by a factor of about two or more: with the
   chiller's 37 degC condensing, the Carnot COP falls from 8.4 at its 4 degC evaporator to 3.3
   at a -35 degC one. That would be a link to a guess.

Options considered: (a) a treatment entry without a range (links all 38, the brines understated);
(b) per-process overrides for the six that fit (the next plant at 6 degC or warmer would be a gap
again, and nothing would stop an override for a brine); (c) a range on the shared entry, checked
by the build like an Atlas utility's.

## Decision

1. **A shared technosphere entry may state its operating range** as a `carrier` in the form of a
   dataset exchange's (`kind` cold, heat or steam, `temperature` in degC, `pressure` in bar(a),
   `level`, `source`). The build checks an exchange's own carrier against it with the same rule
   as for an Atlas utility (`carrier_refusal`: cold serves a need at its temperature or warmer,
   steam at its pressure or below, heat up to its temperature):
   - linked implicitly (the inventory key's chemical, the dataset's `link.factor`) and outside
     the range: a **reported gap** with the reason, exported unlinked, the process preliminary
     (ADR 0022, ADR 0026), as an output whose chemical maps to a supply is (ADR 0042);
   - named by an override's `use:` and outside the range: an **error**, as an explicit
     `link.dataset` outside an Atlas utility's range is;
   - an exchange without a carrier is not checked (as for the Atlas utilities).
2. **`chilled-water`** is a treatment entry (`treatment: true`) with the carrier
   `{kind: cold, temperature: 6.0}` of `utility-chiller`'s product. Its background alternative is
   the screening proxy `chilled-water`, per kWh of cold: the chiller's electricity plus the
   cooling-water proxy's pumps and fans for its condenser heat (0.2158 kWh), its R-134a make-up
   and its compressor oil. With `install(prefer_atlas=True)` (the default) a consumer links the
   Atlas chiller instead, which also counts its refrigerant lost to air. A proxy of background
   inputs cannot carry that emission; the proxy's `source` says so.
3. Colder levels (chilled water below 6 degC, brines) stay gaps until a utility of their level
   exists (a second chiller design or a brine refrigeration unit), each with its own entry and
   range. A plant at 5 degC is not linked to the 6 degC chiller on the argument that the
   difference is small: the range is the chiller's, and a consumer that can take 6 degC water can
   say so in its own carrier.

## Consequences

- Six exchanges are linked (acetylsalicylic-acid-1, copper-i-chloride-1, glycine-1,
  methanethiol-1, pvc-1, tris-1 `product:CHW`, at 6 to 10 degC); the strict build's gaps fall
  from 893 to 887. The other 32 stay gaps, now with the reason "serves a narrower range: cold at
  X degC is below the supply's 6 degC" instead of "no mapping".
- `chlor-alkali-1`'s `product:CHW` keeps its own override (mapped free, its chiller in its
  auxiliary power).
- The rule is general: a later entry for steam or heat may state its range too. No existing entry
  states one, so no other link changes.
- `tests/test_utilities.py` checks the link in range, the gap and the error outside it, and that
  the proxy's amounts follow the chiller's dataset (a change of the chiller fails the test until
  the proxy follows).
- Open: a brine or low-temperature refrigeration utility (19 of the 32 gaps) and a chilled-water
  design at 5 degC or colder (13).

## Evidence

- `lci/mappings.yaml`: `technosphere.chilled-water`, `proxies.chilled-water`.
- `scripts/build_lci.py`: `Linker.range_refusal`, `Linker.refuse_range`, their calls in
  `Linker.resolve`.
- `schemas/lci-mappings.schema.json`: `technosphere_entry.carrier`.
- `tests/test_utilities.py`: `test_heat_to_chilled_water_links_the_chiller_in_its_range`,
  `test_heat_to_colder_chilled_water_or_brine_is_a_gap`,
  `test_the_chilled_water_proxy_follows_the_chiller_dataset`.
- `processes/utility-chiller/DESIGN.md` D-008 (the consumers and the need for a shared decision).
