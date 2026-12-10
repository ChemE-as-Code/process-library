# Narrative: nitromethane and co-products by vapour-phase propane nitration

Propane and nitric acid react in the vapour phase in a cooled tubular reactor at about 370 C and 1.3 MPa with
a large propane excess (4 mol per mol of acid). The radical reaction nitrates propane at the secondary and
primary carbon (2- and 1-nitropropane) and, by C-C scission, forms nitroethane and nitromethane together with
formaldehyde and acetaldehyde; side oxidation gives acetone, CO2 and NO (and a little N2O). The four
nitroalkanes always appear together, so the plant is a multi-output process: nitromethane is one of four
co-products of one reaction and one separation train.

**Feed and reaction (FEED, RXN).** Fresh 60 wt% nitric acid, recovered 45 wt% acid, fresh and recycled propane
are mixed, vaporised and heated in a fired heater coil (E-101, with the reactor's own heat recovered into it);
the heater burns the light ends of the product work-up and a natural gas trim. The reactor (R-101) converts the
acid completely and about 13 % of the propane per pass. The effluent is quenched with cooling water to 40 C and
separated into a gas, an organic layer and an aqueous layer (V-201).

**Propane and NOx loops (REC).** The gas passes a propane recovery (lumped absorption, 99.8 % recovery) and the
propane returns through the recycle compressor. The off-gas (NO, N2O, CO2, propane slip) is mixed with compressed
air and process water; the NOx absorber (T-401) converts 95 % of the NO to acid, which is recovered at 45 wt%
and sent to the reactor; the vent gas passes a thermal oxidiser that burns the propane slip.

**Aqueous layer (AQ).** A stripper (C-701) returns the dissolved nitroalkanes and part of the aldehydes to the
organic layer; its bottoms, with the decanter water of the light-ends column, are the aldehyde-bearing
wastewater.

**Work-up (ORG).** The organic layer, with the stripper overhead, goes to a light-ends and dehydration column
(C-601) that removes aldehydes, acetone and water; the light ends are fired in the heater. Three columns cut
nitromethane (C-602), nitroethane (C-603) and 2-nitropropane against 1-nitropropane (C-604).

**Safety (concept level).** Nitromethane and its salts are energetic; the plant has no isolated dry nitronate
salts, no alkaline wash step is modelled, and the reactor-hazard screen (DESIGN.md D-010) has no TD24 or MTT
so no Stoessel class is assigned. A vapour-phase propane/acid/NOx mixture is a flammability and explosion
hazard and the NO oxidation with air is kept away from the propane loop (DESIGN.md I-02).
