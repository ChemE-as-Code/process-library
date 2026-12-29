# Butyrolactone: route and process boundary

[Issue #880](https://github.com/ChemE-as-Code/process-library/issues/880) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: gas-phase dehydrogenation of 1,4-butanediol over a supported copper catalyst, in a
hydrogen carrier-gas loop, as the reference case for gamma-butyrolactone (GBL).** GBL is sold in the
United States as an intermediate and as a solvent, it has no producer in this library, and one
library process already buys it (`n-methyl-2-pyrrolidone-1`) against a stoichiometric estimate.

No process ID is selected or reserved, and no `coverage.yaml` entry is proposed here. Calculation
maturity and review are both **not assessed**. This is an unreviewed discovery brief, not a design.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or
estimate without a source, **OPEN** a gap, and *calculated* a value worked out here from cited
numbers.

**Rule for numbers.** Process and property values come only from US patents without a copyright
notice, US government publications, and MIT- or CC BY-licensed material, plus this library. Company
pages, market reports, news articles and encyclopedias support qualitative statements only; where
they were the only place a number was found, the number is left out and the item is **OPEN**.
Pure-component property values computed by an open-source package from tables it bundles are used
as **single facts with their source**, following
[ADR 0037](../adr/0037-package-property-values-are-single-facts.md): the package, its version, the
method and the underlying compilation are named, the compilation is not read or copied here, and
such values are not called open data.

## Product, grade and demonstrated service

Gamma-butyrolactone (GBL, 2(3H)-furanone dihydro-, C<sub>4</sub>H<sub>6</sub>O<sub>2</sub>,
CAS 96-48-0) is a merchant chemical in the United States. EPA's 2024 Chemical Data Reporting
collection (1) records it under that CAS number with:

- a **nationally aggregated production volume of 100,000,000 to <250,000,000 lb** in each of the
  reporting years 2020, 2021, 2022 and 2023 (1a). At the exact pound definition
  (1 lb = 0.45359237 kg) that band is **45,359 to 113,398 t/a** (*calculated*);
- **four US sites reporting domestic manufacture** of it for 2023 (1b): BASF Corp, Geismar LA;
  Lyondell Channelview facility, Channelview TX; ISP Chemicals LLC (Ashland), Calvert City KY; and
  ISP Technologies Inc (Ashland), Texas City TX, which reports both manufacture and import. Each of
  those four claims its own production volume confidential (CBI), so **no site capacity is
  available** from this source, and the route each site uses is **not reported in CDR**. One further
  row, whose site is withheld as CBI, reports both manufacture and import with a 2023 domestic
  volume of 48,381 lb (21.9 t, *calculated*), more than three orders of magnitude below the lower
  edge of the national band; what that site does is not stated in the source;
- industrial use reported as **"processing as a reactant"** with function category *Intermediate*,
  and as a **solvent**, in sectors including basic organic chemical manufacture, paint and coating
  manufacture, adhesives, and computer and electronic product manufacture (1c).

That establishes a saleable product at commercial scale with a documented industrial service. It
does **not** establish which route any of those sites runs.

**Reference product proposed: 1 kg of GBL contained in the distilled product.** A sales
specification (assay, water, colour, acidity) is **OPEN**: no openly licensed producer specification
was found, and none is invented here. For the arithmetic below the product is taken as pure GBL
(**ASSUMED**); for a measured mass fraction *w* the reaction quantities scale by *w*, and the
remaining 1000(1 − *w*) g of impurities need their own account.

## Routes and demonstrated scale

| Route | Demonstrated scale in the sources read | Process evidence | Decision |
| --- | --- | --- | --- |
| **1,4-Butanediol (BDO), gas phase, supported Cu, hydrogen carrier gas** | Bench-continuous only in the open sources read: a 300 ml heated reactor with two vaporisers, three condensers and a 50 l (STP)/h circulating-gas pump, fed 42–125 g/h of BDO (3, col. 3 ll. 59–67 and col. 4 ll. 1–5). Commercial scale **OPEN** (the US sites of (1b) do not report routes); Ullmann (6) calls this the most important industrial route, qualitatively | **Two separate bench experiments, in two different patents; no single one reports all four of conversion, GBL selectivity, the THF split and a hold time.** (3), Example 1: 210 °C, about 1 bar absolute, conversion >99.7 % (a limit, not a measured value) with 99 % selectivity to GBL, held at least one week; no THF split reported (3, col. 4, ll. 23–37). (2), Example 1: another patent's catalyst in another window — 270 °C, 4 kg/cm²G, 4 mol H<sub>2</sub> per mol BDO, WHSV 3.0 h<sup>-1</sup> (2, col. 7, ll. 13–21, 36–44 and 63–68) — giving 99.49 % conversion with 97.93 % selectivity to GBL and 0.17 % to THF, with no time on stream reported (2, col. 8, ll. 3–6). The two are not one operating point and are not combined into one here | **Selected**, on the library and inventory grounds below, not on better data than row 2 |
| Maleic anhydride (MA) or succinic anhydride, vapour phase, Cu/Cr | Pilot: a 1 inch tube with a 3 m bed, 2320 g of catalyst, 160–235 g/h of MA, run to 776 h on stream (4, col. 3 ll. 44–50 and col. 4 ll. 1–26) | 237–272 °C at 5 bar, H<sub>2</sub>/MA 70–129 mol/mol, complete MA conversion, molar GBL yield 94–96 % with succinic anhydride, THF and "others" as the rest (4, col. 4, ll. 8–26) | Variant. **The best-instrumented and longest open run of any row**: one experiment that reports conversion, the product yields *and* 776 h on stream at a larger bed than either bench rig of row 1. No commercial unit evidenced |
| Dimethyl maleate (maleate-ester) hydrogenolysis, GBL drawn off as a co-product of BDO/THF | **None demonstrated in the sources read.** What they show is an *offer* and a *construction*, neither of which is GBL made: the licensor's current catalogue page offers the technology, which makes BDO, THF and GBL in one train, under the DAVY name (7a), and a trade report of 2023 names a single BDO plant under construction in China on that licence (7b). A licence on offer is not an operating unit; a plant under construction in 2023 is not reported as producing, and the report's product is BDO, with THF and GBL named as co-products of the technology rather than as output demonstrated at that site. **Operating scale OPEN**, as are the plant's capacity, the BDO/THF/GBL split and every operating datum: both sources are copyrighted company or trade material, so no number is taken from them | None collected under the rule for numbers | Not selected. No demonstrated GBL production and no open data, on top of a multi-product allocation; it is also the BDO variant `1-4-butanediol-1` already rejected for the same reason |
| Reppe acetylene chain (acetylene + formaldehyde → butynediol → BDO), then dehydrogenation | Historical and current as the *upstream* of row 1; covered in this library by `acetylene-1`, `formaldehyde-1` and `1-4-butanediol-1` | — | Not a separate GBL route: it is how the BDO feed of row 1 is made |
| Bio-based: fermentation to poly(4-hydroxybutyrate) then depolymerisation; hydrogenation of fermentation succinic acid | No commercial plant, per the encyclopedia cross-reference (6), qualitative only | None collected | Not selected. Scale **OPEN** |

**Why row 1 — and what it is *not* chosen for.** Row 1 does not have the better experimental
evidence, and this brief does not claim it does. Its two cases are **different experiments in
different patents**, each incomplete on its own: (3) Example 1 holds a run for at least a week but
reports conversion only as the limit >99.7 % and gives no THF split, while (2) Example 1 gives the
conversion and the GBL/THF split but at another catalyst, temperature and pressure and with no time
on stream. Quoting the hold time of (3) beside the selectivity of (2) would describe an experiment
neither patent ran, so the two are kept apart throughout this brief: the balance below uses (2)
Example 1 alone, and (3) is used for the process concept, the operating window and a separate
cross-check. Row 2 is the single best-instrumented open run of the three — one experiment with
complete MA conversion, 94–96 % molar GBL yield *and* 776 h on stream (4) — so on data quality and
run length it leads.

The selection rests on three things that *are* evidenced:

- **It closes inside the library.** The feed comes from `1-4-butanediol-1`, the THF by-product and
  the GBL consumer (`n-methyl-2-pyrrolidone-1`, and brief 737 behind it) already exist, so the
  entry can be built on library upstreams instead of a bought feed.
- **Hydrogen direction.** The route *exports* about 0.0468 kg of hydrogen per kg of GBL where row 2
  *consumes* about 0.0702 kg/kg ideally (*calculated*, see the balance). For an inventory that is
  the decisive structural difference between the two, independent of either one's data quality.
- **One reaction, one product.** A single dehydrogenation step with hydrogen as the only co-product
  avoids the multi-product allocation of row 3, and Ullmann (6) calls this the most important
  industrial route, qualitatively.

Row 2 remains the open variant on better data and should be revisited if a maleic-anhydride chain is
preferred: `maleic-anhydride-1` exists, so that chain could also be closed inside the library. That
choice is left to a person — see [what is still needed](#what-is-still-needed).

## Overlap with what the library already has

| Library item | Relation to this scope | What this scope adds |
| --- | --- | --- |
| `1-4-butanediol-1` (Reppe BDO, 100 kt/a, concept) | Supplies the feed of the selected route | A downstream unit that consumes BDO and exports hydrogen |
| `thf-1` (THF by BDO dehydration) | Competing consumer of the same BDO; THF is also the small by-product of the selected route | Nothing duplicated: different reaction, different catalyst |
| `n-methyl-2-pyrrolidone-1` | Consumes GBL as a bought feed. Its LCA stands GBL up as a stoichiometric estimate proxy (`gamma-butyrolactone` in `lci/mappings.yaml`: BDO → GBL + 2 H<sub>2</sub>, 1.0468 kg BDO per kg GBL, hydrogen allocated by mass) and its DESIGN.md lists a library GBL producer as open input I-04 | A BDO demand worked out from a patent bench example, **2.64 % above** that stoichiometric proxy (see the balance and its cross-check below; not a plant figure), and by-products the proxy has no room for |
| [Brief 737, 2-pyrrolidone](737-2-pyrrolidone.md) | Takes delivered GBL "pending #880" and names ammonia amidation as its route | This brief is the producer that brief waits for |
| `maleic-anhydride-1` | Feed of route row 2 | Only relevant if row 2 is chosen later |
| `thiamine-1` | Uses acetylbutyrolactone, an unlinked input made from GBL | Out of scope here; the condensation step is a separate process |

GBL is the missing link between the library's BDO/maleic-anhydride block and its pyrrolidone block.

## Boundary and functional unit

| Item | Basis or boundary |
| --- | --- |
| Functional unit | 1 kg of GBL contained in the distilled product. Sales specification **OPEN**; purity taken as 100 % for arithmetic (**ASSUMED**) |
| Plant scale | **OPEN.** No site capacity is published: each of the four named US manufacturing sites claims its own production volume confidential (1b), and the one row that does report a volume, 21.9 t for 2023, withholds the site instead; the national band (1a) covers all sites and all routes together |
| Inside the boundary | BDO receipt and vaporisation into the recycled carrier gas; the fixed-bed dehydrogenation reactor and its heat supply; product condensation and gas–liquid separation; the carrier-gas recycle compressor and the net-hydrogen purge; the distillation train on the crude lactone up to the product tank; vents, aqueous draw and heavy ends up to the point of handover for treatment |
| Outside the boundary | BDO manufacture (`1-4-butanediol-1`); the hydrogen export network; utility generation; catalyst manufacture; downstream conversion to pyrrolidones; waste treatment itself |
| Feed state | BDO as delivered by `1-4-butanediol-1` (99.95 wt% product). Feed temperature and pressure **OPEN** |
| Reactor | Fixed bed of supported copper. Operating window from (3, col. 3, ll. 17–23): gas phase at 150–300 °C, preferably 180–260 °C, 1–40 bar absolute, in particular about 1 bar; the worked examples run at 210 °C (3, col. 4, ll. 23–37). An alternative open window, with the THF split reported, is 230–270 °C at 4 kg/cm²G with 4 mol hydrogen per mol BDO (2, col. 7, ll. 36–44) |
| Carrier gas | Hydrogen-containing circulating gas, with part of the hydrogen made by the reaction returned and the rest discharged (3, col. 3, ll. 31–47). **Recycle ratio, purge composition and compressor duty: OPEN.** The 50 l (STP)/h of the bench rig (3, col. 4, ll. 1–3) is apparatus data, not a design ratio |
| Separation | Condensation of the crude lactone, then distillation; the patents name distillation or extraction and the return of unconverted BDO (3, col. 3, ll. 51–56) without column data. **Column count, pressures, splits and refluxes: OPEN** |
| Recycles | Return of unconverted BDO is described (3, col. 3, ll. 54–56); whether it is economic at >99 % conversion is **OPEN**. The balance below counts unconverted BDO as leaving with the heavy ends, which is the conservative reading |
| Catalyst | Copper on SiO<sub>2</sub>: after calcination 5–50 wt% CuO, that is 4–40 wt% Cu (3, col. 3, ll. 10–14), the examples using a 93 % SiO<sub>2</sub> / 7 % CaO carrier with 0.8 wt% Na<sub>2</sub>O (3, col. 4, ll. 13–15); chromium-containing copper catalysts are the older alternative (2). Catalyst life beyond the "at least one week" and "at least 2 weeks" held in the examples (3, col. 4, ll. 35–36 and 49–51) is **OPEN**, as are catalyst charge, replacement interval and disposal |

## Reference mass balance

Basis: US 5,210,229, Example 1 at 270 °C (2, col. 8, ll. 3–6), which is the one open case giving the
BDO conversion **and** both reported selectivities, so the unassigned part can be stated instead of
hidden:

- conversion of 1,4-butanediol **99.49 %**
- selectivity to gamma-butyrolactone **97.93 %**
- selectivity to tetrahydrofuran **0.17 %**
- unassigned, *calculated* as 100 − 97.93 − 0.17 = **1.90 %**

Reaction conditions of that example (2, col. 7, ll. 13–21 and 36–44; Example 1 repeats them and
changes only the temperature, col. 7, ll. 63–68): 2.5 g of catalyst in a 15 mm stainless tube,
4 kg/cm²G, 4 mol hydrogen per mol BDO, weight hourly space velocity 3.0 h<sup>-1</sup>. These are
**bench** conditions; they are used here as yield evidence, not as a design point.

Reactions (atom-balanced, written here):

- C<sub>4</sub>H<sub>10</sub>O<sub>2</sub> → C<sub>4</sub>H<sub>6</sub>O<sub>2</sub> + 2 H<sub>2</sub> (dehydrogenation to GBL)
- C<sub>4</sub>H<sub>10</sub>O<sub>2</sub> → C<sub>4</sub>H<sub>8</sub>O + H<sub>2</sub>O (dehydration to THF)

Molar masses from the `chemicals` package (5): BDO 90.121, GBL 86.08924, THF 72.10572,
H<sub>2</sub> 2.01588, H<sub>2</sub>O 18.01528 g/mol.

Steps, per 1 kg of GBL (*calculated*; **ASSUMED**: a single pass, steady state, no losses outside
the listed streams, the unconverted BDO leaving with the heavy ends, and one BDO consumed per
molecule of unidentified by-product):

1. GBL made: 1000 / 86.08924 = **11.61585 mol**
2. BDO converted: 11.61585 / 0.9793 = **11.86138 mol**
3. BDO fed: 11.86138 / 0.9949 = **11.92219 mol** → 11.92219 × 90.121 = **1074.439 g**
4. BDO unconverted: 11.92219 − 11.86138 = 0.06080 mol → **5.480 g**
5. THF: 0.0017 × 11.86138 = 0.02016 mol → **1.454 g**; its water, one per THF: 0.02016 × 18.01528 = **0.363 g**
6. Hydrogen: 2 × 11.61585 = 23.2317 mol → **46.832 g**
7. BDO going to unidentified by-products: 0.0190 × 11.86138 = 0.22537 mol → **20.310 g**, carried
   out as one lumped stream of the same mass under **ASSUMED L-1** below

| Stream (per kg GBL) | In | Out |
| --- | ---: | ---: |
| 1,4-Butanediol fed | 1074.439 g | |
| GBL product | | 1000.000 g |
| Hydrogen (net under **L-1**, to the purge) | | 46.832 g |
| Tetrahydrofuran | | 1.454 g |
| Water of the THF reaction | | 0.363 g |
| Unconverted BDO | | 5.480 g |
| Unidentified by-products, lumped (**ASSUMED**, see below) | | 20.310 g |
| **Sum** | **1074.439 g** | **1074.439 g** |

**The balance closes on an assumption, not on evidence.** The last line is the 20.310 g of BDO that
step 7 sends to products the patent does not identify (1.89 % of the feed). It is carried out as a
single lumped stream under **ASSUMED L-1: the unidentified products retain every atom of the BDO
that formed them** — no further hydrogen or water is split off inside the lump. That assumption, and
nothing measured, is what makes the two columns equal.

**The composition stays uncertain, and so do the lump's mass and the net hydrogen.** Two other
scenarios show how the split moves with the assumption (*calculated*; the BDO feed stays at
1074.439 g because the conversion and selectivities are held fixed):

| Illustrative scenario for the unidentified 1.90 %, per kg GBL | Lump | Net hydrogen | Extra water |
| --- | ---: | ---: | ---: |
| **L-1**, all atoms of the BDO retained (used above) | 20.310 g | 46.832 g | 0 g |
| Dehydrogenated like GBL, 2 H<sub>2</sub> lost per BDO | 19.401 g | 47.741 g | 0 g |
| Dehydrated like THF, one H<sub>2</sub>O lost per BDO | 16.250 g | 46.832 g | 4.060 g |

**These are illustrative scenarios, not bounds.** The patent does not identify the products, so other
chemistry can fall outside all three rows. Hydrogenolysis to n-butanol, for example
(C<sub>4</sub>H<sub>10</sub>O<sub>2</sub> + H<sub>2</sub> → C<sub>4</sub>H<sub>10</sub>O +
H<sub>2</sub>O, atom-balanced, written here as an illustration and not reported by the source),
would *consume* hydrogen and put the net figure below 46.832 g. The 1.90 % is also a difference
between reported figures, so it carries their measurement error. The range of the lumped outlet and
of the net hydrogen is therefore **OPEN**. An inventory must not treat the 20.310 g as a known
stream: its identity, phase and route to treatment are **OPEN** — see
[what is still needed](#what-is-still-needed).

### Stoichiometric cross-check

An ideal plant, 100 % conversion and 100 % selectivity: 90.121 / 86.08924 = **1.0468 kg BDO per kg
GBL**, making 2 × 2.01588 / 86.08924 = **0.04683 kg hydrogen per kg GBL** (*calculated*).

The balance above needs 1.07444 kg BDO per kg GBL, **2.64 % above** the stoichiometric ideal
(*calculated*: 1.07444 / 1.04683 − 1). That is one bench example, not a plant figure.

The other open case (3, col. 4, ll. 23–37) reports 99 % selectivity but only a **limit** on
conversion, >99.7 %. At that selectivity, and on the same basis (unconverted BDO not returned), it
gives an upper limit (*calculated*):

- at 99.7 % conversion, 1.04683 / (0.997 × 0.99) = 1.06059 kg BDO per kg GBL, which is
  1 / (0.997 × 0.99) − 1 = **1.314 % above ideal** (*calculated*). The reported conversion is
  higher, so the demand is **below 1.06059 kg/kg, that is less than 1.314 % above ideal**. Note
  that 1.314 % rounds up, not down: the case does not establish a demand below 1.31 %;
- complete conversion would give 1.04683 / 0.99 = 1.05741 kg/kg, 1.01 % above ideal. This is the
  arithmetic limit at exactly 99 % selectivity, not a measured demand.

So the second case shows that a demand below the 2.64 % of the balance was reached on the bench. It
does not demonstrate a lower bound on BDO demand, and the two cases do not bracket a plant: the plant
figure is **OPEN**.

This matters for the library: `n-methyl-2-pyrrolidone-1`'s LCA proxy uses exactly the ideal
1.0468 kg BDO per kg GBL. The demand is 2.64 % above the proxy in the balance case, and above it by
less than 1.314 % in the second case at its stated selectivity. The size of the shortfall for a real
plant is **OPEN**. The proxy also leaves no room for the THF, water and unidentified by-products.

For comparison, the maleic-anhydride route of row 2 runs
C<sub>4</sub>H<sub>2</sub>O<sub>3</sub> + 3 H<sub>2</sub> → C<sub>4</sub>H<sub>6</sub>O<sub>2</sub>
+ H<sub>2</sub>O (atom-balanced, written here: **one** water per GBL, not two). Ideally it would
need 98.05688 / 86.08924 = **1.1390 kg MA per kg GBL** with 3 × 2.01588 / 86.08924 = **0.0702 kg
hydrogen consumed** and 18.01528 / 86.08924 = **0.2093 kg water made**; at the 96.8 % molar yield of the
445 h row of (4, col. 4, l. 18) it would need **1.1767 kg MA per kg GBL** (*calculated*). That route
*consumes* hydrogen where the selected route *exports* it — the decisive difference for an inventory.

## Hydrogen and heat

**Hydrogen is a co-product, not a feed, of the selected route:** 46.832 g per kg of GBL
from the GBL reaction (*calculated*, step 6). The hydrogen made or consumed in forming the
unidentified by-products, and the losses from the loop and its purge, are **OPEN**. Allocation
between GBL and that hydrogen is a decision for the process entry; the existing proxy in
`lci/mappings.yaml` allocates by mass.

**Reaction heat, indicative.** Ideal-gas formation enthalpies at 298.15 K, each a single value
queried from the `chemicals` package (5) and used under
[ADR 0037](../adr/0037-package-property-values-are-single-facts.md) as a fact from the compilation
the package carries it from, which was **not read here**: BDO(g) −428.7, GBL(g) −366.5,
THF(g) −184.1 kJ/mol by method `CRC` (underlying work: the CRC Handbook of Chemistry and Physics);
H<sub>2</sub>O(g) −241.822 and H<sub>2</sub>(g) 0.0 kJ/mol by the package's default `ATCT_G`
(the Active Thermochemical Tables of Argonne National Laboratory, also not read here; the `CRC`
values, −241.8 and 0.0, agree).

- Dehydrogenation: −366.5 + 2 × 0.0 − (−428.7) = **+62.2 kJ/mol**, that is
  62.2 / 0.08608924 = **+722.5 kJ per kg of GBL** (*calculated*) — endothermic.
- The THF side reaction: −184.1 + (−241.822) − (−428.7) = **+2.8 kJ/mol** (*calculated*), negligible
  beside the main one at 0.17 % selectivity.

**Method spread.** The two values that decide the answer come from one compilation, so the figure is
only as firm as that choice. Repeating the main reaction with the package's `WEBBOOK` values
(BDO −426.23, GBL −368.21 kJ/mol, carried from the NIST Chemistry WebBook, also not read here)
gives **+58.0 kJ/mol**, that is **+674 kJ per kg of GBL** (*calculated*), about 7 % below the `CRC`
figure. Take the reaction heat as roughly 0.67–0.72 MJ per kg of GBL, indicative only.

That is a reaction enthalpy at 298.15 K, not a duty. **OPEN:** the vaporisation of BDO, the sensible
heat to reaction temperature, the heat carried by the circulating gas, the condenser and column
duties, and therefore the hot-oil, steam and cooling-water demands and the compressor power. None of
them is estimated here.

## Safety, health and environment

**Not assessed.** No hazard assessment, no classification and no emission inventory were made for
this brief, and nothing here should be read as an assurance about any stream. What the sources do
record is that EPA collects this substance under TSCA Chemical Data Reporting (1) and that the
patents run the reaction with hydrogen in a closed circulating-gas loop with a purge
(3, col. 3, ll. 40–47). A process entry needs its own hazard work, including the hydrogen
purge, the copper catalyst's reduction and discharge, and the product's regulatory status in each
market.

## What is still needed

- **OPEN — the unidentified 1.90 %.** Identity, phase and yields of the by-products other than THF.
  The balance above closes only through **ASSUMED L-1**. Measured identities **and amounts** are
  needed to replace the lumped outlet, to correct the net hydrogen and water for these reactions, and
  to size the heavy-ends stream and route it to treatment. How closely the hydrogen would then be
  known depends on those measurements and on the loop losses, and is not estimated here.
- **OPEN — plant scale and specification.** A site capacity and a sales specification from an openly
  licensed source. CDR gives the national band only (1a); the four named sites each withhold their
  production volume as CBI, and the single row that reports one withholds the site (1b).
- **OPEN — the carrier-gas loop.** Recycle ratio, purge rate and composition, hydrogen purity and
  recovery, compressor duty.
- **OPEN — distillation.** Number of columns, pressures, splits, reflux ratios, where the water and
  the THF leave, and whether unconverted BDO is recycled or burnt with the heavies.
- **OPEN — energy.** Vaporiser, reactor, condenser and reboiler duties per kg, and the utility mix
  behind them.
- **OPEN — catalyst.** Charge per tonne of annual capacity, life beyond the weeks of the examples,
  and end-of-life handling.
- **Decision for a person:** whether the first GBL entry should be the BDO route selected here, or
  the maleic-anhydride route of row 2, which has the better-instrumented open pilot (4) and attaches
  to `maleic-anhydride-1`.

## Sources

Every row states what its terms allow. Only rows 1–5 carry numbers used above.

1. **US EPA, 2024 Chemical Data Reporting (CDR) public database**, CSV release of 2026-04,
   <https://www.epa.gov/chemical-data-reporting> (file listing at
   <https://www.epa.gov/chemical-data-reporting/access-cdr-data>, downloaded 2026-12-29). A work of
   the US federal government; no copyright asserted. Used for scale, sites and reported use:
   (1a) *2024 CDR Nationally Aggregated Production Volumes.csv*, row "2(3H)-Furanone, dihydro-",
   CASRN 96-48-0, columns for 2020–2023; (1b) *2024 CDR Manufacture-Import Information.csv*, the 13
   rows for CASRN 96-48-0, fields SITE NAME, SITE CITY/STATE, ACTIVITY and 2023 DOMESTIC PV;
   (1c) *2024 CDR Industrial Processing and Use Information.csv*, the 18 rows for the same CASRN,
   fields INDUSTRIAL FUNCTION CATEGORY, INDUSTRIAL TYPE OF PROCESS OR USE OPERATION and INDUSTRIAL
   SECTOR. Company and site names are reproduced as the public filing lists them.
2. **US 5,210,229 A**, T. Ichiki, K. Mori, S. Suzuki, H. Ueno, K. Kobayashi (Tonen Chemical
   Corporation), filed 1992-07-16, granted 1993-05-11, *Process for the preparation of
   gamma-butyrolactone*. Scan read at
   <https://patentimages.storage.googleapis.com/f0/b0/8a/5ea6e53fd80ecd/US5210229.pdf>; description
   at <https://patents.google.com/patent/US5210229A/en>. US patent text, no copyright notice on the
   document; per USPTO terms such text is typically not subject to copyright. Column and line
   numbers were read from the printed margin markers, and the Example 1 and Comparison Example 1
   result tables were confirmed on a zoomed render of page 7 (columns 7 and 8). Used for the
   conversion/selectivity basis of the balance and the alternative operating window.
3. **US 5,955,620 A**, H. J. Mercker and others (BASF Aktiengesellschaft), filed 1997-09-04, granted
   1999-09-21, *Dehydrogenation of 1,4-butanediol to γ-butyrolactone*. Scan at
   <https://patentimages.storage.googleapis.com/04/88/c3/945b3ad71f4663/US5955620.pdf>; description
   at <https://patents.google.com/patent/US5955620A/en>. Same terms as row 2; Examples 1 and 2 and the operating window confirmed on
   zoomed renders of page 3 (columns 3 and 4). Used for the process concept
   (vaporiser, fixed bed, condensation, circulating gas with purge), the operating window, the
   catalyst and the cross-check case.
4. **US 6,492,535 B1**, G. L. Castiglioni and C. Fumagalli (Lonza S.p.A.), PCT filed 1999-01-19
   (PCT/EP99/00336), granted 2002-12-10, *Process for the production of gamma-butyrolactone*. Scan
   at <https://patentimages.storage.googleapis.com/ae/04/c7/cf46b71d2f0544/US6492535.pdf>;
   description at <https://patents.google.com/patent/US6492535B1/en>. Same terms as row 2; Table 2
   confirmed on a zoomed render of page 3, column 4. Used for the maleic-anhydride route row: pilot
   size, conditions and molar yields.
5. **`chemicals` 1.5.2**, Caleb Bell and contributors, MIT licence,
   <https://github.com/CalebBell/chemicals> (queried 2026-12-29). Functions `search_chemical` (molar
   masses) and `Hfg` (ideal-gas formation enthalpy at 298.15 K). Methods and underlying works, as
   [ADR 0037](../adr/0037-package-property-values-are-single-facts.md) requires: `CRC` for BDO, GBL
   and THF (the CRC Handbook of Chemistry and Physics), `ATCT_G` for water and
   hydrogen (the Active Thermochemical Tables, Argonne National Laboratory), `WEBBOOK` for the BDO
   and GBL cross-check (the NIST Chemistry WebBook). **None of those compilations was read here, and
   no table, row set or coefficient from them is reproduced**: only the single values printed above
   were queried, and they are facts cited to their compilation, not open data. The enthalpies are
   used only for the indicative reaction heat, not for a duty. Access: open-source package queried;
   single values, facts only.
6. **Ullmann's Encyclopedia of Industrial Chemistry, "Butyrolactone"**,
   <https://doi.org/10.1002/14356007.a04_495.pub2>. Copyright Wiley; reached through the issue's
   cross-reference comment. Qualitative only — which routes exist, which is described as the most
   important, and that the bio-based routes have no commercial plant. **No number, table, figure or
   wording is taken from it.**
7. The maleate-ester route's licensor, named so the claim can be checked. Copyrighted company and
   trade material, no open licence; read only to confirm that the route is offered and built.
   **No number is taken from either**, so capacities and product splits stay **OPEN**:
   (7a) **Honeywell Technologies (Chemical Technologies, the former Johnson Matthey Catalyst
   Technologies, which holds the DAVY butanediol process)**, process-technology catalogue page
   *Chemicals Process Technology & Catalysts*, entry "Butanediol and Derivatives — BDO, THF, GBL and
   DMS", <https://www.honeywell.com/us/en/lp/ct/overview/chemicals> (read 2026-12-29). The former
   Johnson Matthey page for the same process,
   <https://matthey.com/products-and-markets/chemicals/process-licensing/butanediol-products-bdo-gbl-thf-dms>,
   now redirects to that owner's site (checked 2026-12-29);
   (7b) M. Cozier, *World's largest butanediol facility to use Johnson Matthey technology*, SCI News
   (Society of Chemical Industry), 2023-06-08,
   <https://soci.org/news/2023/6/worlds-largest-butanediol-facility-to-use-johnson-matthey-technology>
   (read 2026-12-29): a licensed DAVY butanediol plant under construction in China, BDO with THF and
   GBL from maleic anhydride.
8. This library: `processes/1-4-butanediol-1`, `processes/thf-1`, `processes/maleic-anhydride-1`,
   `processes/n-methyl-2-pyrrolidone-1` (DESIGN.md D-003, D-010 and open input I-04),
   `lci/mappings.yaml` (`gamma-butyrolactone` estimate proxy), `coverage.yaml` and
   [brief 737](737-2-pyrrolidone.md). Repository data and designs under CC BY 4.0.
