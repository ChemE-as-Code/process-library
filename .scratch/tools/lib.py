import re
from pathlib import Path
def sub(p, old, new, n=1):
    t = Path(p).read_text(encoding="utf-8"); assert t.count(old) >= 1, (p, old); Path(p).write_text(t.replace(old, new, n), encoding="utf-8")
# registry grade
t = Path("chemicals/chemicals.yaml").read_text(encoding="utf-8")
i = t.index("  - slug: phosphoric-acid\n"); j = t.index("\n  - slug: phosphorous-acid\n", i)
block = t[i:j].rstrip("\n")
block += '''
    grades:
      - slug: thermal-85
        name: Phosphoric acid, 85 wt% H3PO4 solution made from burnt white phosphorus, by mass of the solution
        phase: solution
        concentration: {value: 85, unit: wt%, bound: nominal}
        source: "US EPA (1995) AP-42 section 8.9 (thermal process acid is 75 to 85 % H3PO4)"
        note: "Counted by the mass of the solution (61.6 wt% P2O5), not as H3PO4 100 % and not as the wet-process merchant acid of phosphoric-acid-1. phosphorus-pentoxide-1 makes it as the acid of its tail-gas scrubber (strength ASSUMED, its DESIGN.md D-007)."
'''
t = t[:i] + block + t[j:]
Path("chemicals/chemicals.yaml").write_text(t, encoding="utf-8")
# market test
sub("tests/test_markets.py", '"market:oxygen/lox:RER",\n', '"market:oxygen/lox:RER",\n        "market:phosphorus-pentoxide:GLO",\n')
for f in ("1-action-item", "2-engineering-hold", "3-technical-query", "4-design-change"):
    sub(f".github/ISSUE_TEMPLATE/{f}.yml", '        - "polyamide-66-1"\n', '        - "phosphorus-pentoxide-1"\n        - "polyamide-66-1"\n')
sub("REFERENCE.md", "| [`phosphorus-tribromide-1`]", "| [`phosphorus-pentoxide-1`](processes/phosphorus-pentoxide-1/) | Phosphorus pentoxide by combustion of white phosphorus in dried air (5 kt/a, concept) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |\n| [`phosphorus-tribromide-1`]")
cov = Path("coverage.yaml"); c = cov.read_text(encoding="utf-8"); assert c.endswith("\n")
c += '''  - rank: 211
    id: phosphorus-pentoxide
    title: Phosphorus pentoxide
    chemical: phosphorus-pentoxide
    family: inorganic-chemicals
    volume: {band: "n/a"}
    relevance: {ghg: n/a}
    feeds: [cocarboxylase]
    open_sources: []
    tier: 2
    covered_by: [{process: phosphorus-pentoxide-1, tier: 2, note: "liquid white phosphorus burnt in air dried to a dew point of -40 C (2 % O2 in the burnt gas, US 4,219,533 A Example), water-cooled chamber and gas cooler, 91 % of the phosphorus condensed as powder, the rest scrubbed to 85 wt% phosphoric acid as a co-product; 5 kt/a ASSUMED; balance script (scripts/balance.py), not simulated; reaction heat to cooling water, steam raising only as a variant; allocation by P2O5 content; the phosphorus furnace, thermal phosphoric acid and polyphosphoric acid are outside; concept, unreviewed"}]
    note: >-
      Rank provisional: appended with its covering folder, not yet ranked on the criteria (211,
      contiguous, tests/test_registry.py). Issue #1454. No open world production figure was read,
      so the band stays n/a; the greenhouse gas relevance is not judged, because it rests on the
      white phosphorus, whose furnace has no detailed model in the library.
'''
cov.write_text(c, encoding="utf-8")
d = Path("docs/coverage.md"); L = d.read_text(encoding="utf-8").split("\n")
k = next(i for i, l in enumerate(L) if l.startswith("| 210 |"))
L.insert(k + 1, "| 211 | `phosphorus-pentoxide` | Phosphorus pentoxide | inorganic-chemicals | n/a, to be sourced | n/a | - | cocarboxylase | 2 | phosphorus-pentoxide-1 (T2) |")
d.write_text("\n".join(L), encoding="utf-8")
# benchmarks
b = Path("benchmarks/inorganic-chemicals.yaml"); s = b.read_text(encoding="utf-8")
a = "\ndatasets:\n"; assert s.count(a) == 1
s = s.replace(a, '''
  p2o5-specific-phosphorus:
    title: White phosphorus consumption per kg of phosphorus pentoxide powder
    unit: kg/kg
    description: >-
      White phosphorus fed to the burner per kg of powder collected, all of it on the powder; the
      phosphorus that leaves in the scrubber acid is not credited.
    references:
      - id: us4219533-powder-yield
        range: [0.464, 0.485]
        basis: unallocated
        conditions: {technology: "combustion in dry air or air enriched to about 40 vol% O2, condensation chamber with cooled walls", year: 1980}
        source:
          citation: "Hoechst AG (1980) US 4,219,533 A, Apparatus for the production of hexagonal phosphorus pentoxide: at least 90 % of the phosphorus collected as powder with air, more than 94 % with enriched air"
          url: https://patents.google.com/patent/US4219533A/en
          kind: other
          accessed: "2026-12-24"
        note: >-
          Calculated from the patent's yields: the stoichiometric 0.4364 kg/kg over 0.94 and over
          0.90. A patent, not plant statistics, and not an independent check: the dataset takes its
          yield (91 %) from this patent's example (phosphorus-pentoxide-1 DESIGN.md D-006).
  p2o5-specific-electricity:
    title: Electricity per kg of phosphorus pentoxide powder
    unit: kWh/kg
    no_open_reference: "No open source with a plant's electricity use per kg of phosphorus pentoxide found (searched 2026-12-24: Google Patents US 4,219,533 A, US 4,379,131 A, US 4,525,329 A and US 4,603,039 A read, which give the pressure of the air but no power; US EPA AP-42 section 8.9; web search for consumption per tonne, in English and Chinese). The dataset's value is the calculated power of its air compressor (ASSUMED 600 kPa(a) and efficiencies) and acid pump."
''' + a)
if not s.endswith("\n"): s += "\n"
s += '''  - process: phosphorus-pentoxide-1
    dataset: DATASET
    conditions: {technology: "white phosphorus burnt in dried air (2 % O2 in the burnt gas), condensation chamber with cooled walls, tail gas scrubbed with 85 wt% phosphoric acid", basis: "concept balance by scripts/balance.py on the example of US 4,219,533 A (phosphorus-pentoxide-1 DESIGN.md D-003 to D-007)"}
    kpis:
      p2o5-specific-phosphorus: {expression: feed:P4F / product:P2O5P, per: product:P2O5P, reference: us4219533-powder-yield}
      p2o5-specific-electricity: {expression: feed:POWER / product:P2O5P, per: product:P2O5P}
'''
did = re.search(r"^id: *(\S+)", Path("processes/phosphorus-pentoxide-1/lca/dataset.yaml").read_text(), re.M).group(1)
b.write_text(s.replace("DATASET", did), encoding="utf-8")
Path("markets/phosphorus-pentoxide.yaml").write_text('''# Market of phosphorus pentoxide: what a consumer of the registry slug `phosphorus-pentoxide` links
# to in the Atlas LCI database. Schema: schemas/markets.schema.json; rules: docs/markets.md.
#
# STATE: exported, with a single supplier at an ASSUMED share of 1.0. The Atlas producer,
# phosphorus-pentoxide-1, is added in the same change as this file, because a `process:` that does
# not resolve is a build error.
#
# No open source that splits the production by plant type or region was read (web search and patents,
# 2026-12-24). Every source read makes the oxide by burning white phosphorus: US 4,219,533 A,
# US 4,379,131 A and US 4,525,329 A. They differ in the oxidant (dried air or air enriched with
# oxygen), in the use of the reaction heat (cooling water, or steam at 20 to 80 bar) and in the form
# of the powder. The share of 1.0 stands for all of these and is an assumption, not a statistic.
#
schema: cheme-as-code/markets/v1

markets:
  - product: phosphorus-pentoxide
    region: GLO
    layer: production-mix
    title: Phosphorus pentoxide, powder, production mix (world)
    consumption:
      equals_production: true
      reason: >-
        No trade data is packaged (the terms of UN Comtrade and CEPII BACI are not yet checked for
        redistribution under CC BY 4.0), so consumption is taken equal to production.
    suppliers:
      - process: phosphorus-pentoxide-1
        technology: white-phosphorus-combustion-dried-air
        share:
          value: 1.0
          status: assumed
          source: >-
            ASSUMED: the market stands for the one route the library models, the combustion of white
            phosphorus in dried air without heat recovery, as a single supplier. US 4,219,533 A,
            US 4,379,131 A and US 4,525,329 A all burn white phosphorus; none states a share of
            production. Plants that raise steam from the reaction heat would carry a lower burden.
    excluded:
      - "Transport from the producer to the consumer: not counted, as no open source with a delivery distance was read."
''', encoding="utf-8")
