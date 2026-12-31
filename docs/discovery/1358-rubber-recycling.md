# Rubber recycling by ambient grinding of end-of-life tires

**Unreviewed discovery brief for [#1358](https://github.com/ChemE-as-Code/process-library/issues/1358) under trackers [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and [#306](https://github.com/ChemE-as-Code/process-library/issues/306).** Priority P3. No process ID is reserved. Calculation maturity and review remain unassessed.

**Select ambient size reduction to ground tire rubber.** A recycler can sell screened particles of cured compound without changing the polymer network deliberately. This gives a measurable endpoint at the screen and a published electricity estimate for the grinding operations. Deployment of the exact feed, separation yields and product grade together remains **unverified**.

## Route and boundary

Receive dry, rim-free passenger tires after collection and sorting for reuse. Shred, granulate, remove steel magnetically, aspirate textile and screen the rubber. Return oversize to the mill and collect dust separately. Count only material leaving the line. The product still contains fillers and cure chemicals. Buyer limits on size distribution, wire and fibre are **OPEN**.

The [Basel Convention technical guidelines on used and waste pneumatic tyres](https://www.doe.gov.my/wp-content/uploads/2021/08/Technical-guidelines-for-the-environmentally-sound-management-of-used-and-waste-pneumatic-tyres.pdf) describe ambient processing around figure 5 and two distinct conversion routes in paragraphs 143 and 179–183.

- **Devulcanization** targets sulfur crosslinks to make rubber processable again. It could take the ground product as feed. Selecting it would require evidence of crosslink cleavage and retained polymer quality beyond a sieve analysis.
- **Feedstock recovery by pyrolysis** thermally decomposes rubber under oxygen exclusion to oil, gas and char. It consumes the compound we want to recover and needs a separate reactor balance and char specification.

## Difference from neighbouring briefs

| Neighbour | Where the boundaries meet |
| --- | --- |
| [Tire manufacture #1260](1260-tire-manufacture.md) | Ends with inspected new tires. Service, tread wear and collection intervene before this line receives worn tires. |
| [Rubber compounding #1231](1231-rubber-compounding.md) | Mixes ingredients into uncured SBR compound. This line stops before any blending of recovered particles into a new formulation. |
| `processes/plastic-pyrolysis-1` | Converts plastic waste to raw pyrolysis oil. Grinding tires has no thermal cracking or oil recovery. |
| `processes/waste-incineration-1` | Burns waste for energy. Any combustion of rejected fluff or fines occurs beyond this gate. |

## Mass balance per tonne received

**ASSUMED** dry feed proxy using the new automobile tire fractions in paragraph 6 of the Basel guidelines. Tread loss could raise the reinforcement share per tonne. Treat all metal as steel and split the combined 230 kg filler into 180 kg carbon black and 50 kg silica (**ASSUMED**). Group silica and 10 kg zinc oxide as 60 kg mineral ash equivalent, counted once. Actual laboratory ash is **OPEN**.

Feed in kg = 450 rubber polymer + 180 carbon black + 60 mineral ash equivalent + 90 sulfur and other additives + 160 steel + 60 textile = **1,000**.

The cured compound accounts for 1,000 − 160 − 60 = **780 kg**. For a screening calculation assume complete separation of reinforcement, with 10 kg of compound entrained in fluff, 8 kg captured as dust and 2 kg lost in handling. All splits are **ASSUMED**.

| Outlet | kg per tonne of tires | Calculation or destination |
| --- | ---: | --- |
| Screened ground rubber | 760 | 780 − 10 − 8 − 2 |
| Recovered steel | 160 | Scrap metal for recycling |
| Textile fluff | 70 | 60 fibre + 10 compound |
| Collected dust | 8 | Filter residue |
| Handling losses | 2 | Unrecovered solids |

Output = 760 + 160 + 70 + 8 + 2 = **1,000 kg**. The calculated 76% product yield requires confirmation by weighing all fractions and testing the screened material against a buyer specification.

## Electricity and yield check

The [Washington State report on 6PPD pathways from waste tires](https://app.leg.wa.gov/ReportsToTheLegislature/Home/GetPDF?fileName=Assessing-Environmental-Pathways-of-6PPD-6PPDQ-report_f9e47e0b-e6db-4bbc-a3dc-15b1e86aa73c.pdf#page=63) gives 354 kWh per ton of waste tires for ambient shredding and grinding (table 16). Taking the US ton as 907.185 kg, the calculated demand is 354 × 1,000 / 907.185 ≈ **390 kWh per metric tonne of feed**. Coverage of auxiliary drives and dust extraction is **OPEN**. Obtain a whole-line meter reading paired with the final screen cut and throughput before sizing utilities.

The same report estimates about 30% of incoming mass leaves as wire and fibre. Here steel and fluff carry (160 + 70) / 1,000 = 23%. At 30% with dust and handling losses held fixed, the calculated ground fraction falls to 1,000 − 300 − 8 − 2 = **690 kg**. Feed mix and rubber carried out with reinforcement therefore matter to the saleable yield.
