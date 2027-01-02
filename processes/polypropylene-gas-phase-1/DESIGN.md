# Gas-phase PP design decisions

## D-001 Route and evidence

Use one fluidised bed. Its circulating gas both suspends the powder and
transports heat to an external cooler. This allows the compressor, cooler
and nitrogen purge bin of [lldpe-1](../lldpe-1/) to transfer without
assuming PE kinetics, hexene or an induced condensing agent.
[US20120116029A1](https://patents.google.com/patent/US20120116029A1/en)
¶¶24–27 describe propylene recycle, fluidisation, dew-point margin and a
Ziegler-Natta donor system. Paragraph 59 discusses operation above 72 °C.
[US4543399A](https://patents.google.com/patent/US4543399A/en), claim 37
and the description of eligible homopolymers, support the recycle concept.
We assume dry return gas, without adopting either patent's condensed-mode performance.

OPEN EU POL BREF (2007), §§3.2.5 and 3.3.5. The JRC PDF redirected to
a maintenance notice. No independent PP consumption or emissions range
was recovered from that lead. Benchmark proxies already in the library
are labelled as such.

## D-002 Material basis

ASSUMED 300 kt/a at 8000 h/a for one continuous line with downtime.
Use the isotactic homopolymer pellet basis of [polypropylene-1](../polypropylene-1/),
CAS 9003-07-0. ASSUMED one hydrogen per 1500 repeat units to match
its chain length proxy. The supported Ti catalyst, aluminium alkyl and
donor package is ASSUMED at 0.228 kg/t and stabilisers at 3 kg/t,
rounded screening allowances from that entry's D-010 to hold formulation
comparable. Both enter only the inventory. Ignore residues and additives
in the pellet denominator. No prediction of tacticity or melt flow.

ASSUMED liquid feed containing 0.1 mass % propane, a high purity
grade to limit inert buildup. Set 5 mass % propane in circulating gas
to retain high monomer partial pressure and 40 ppm by mass hydrogen
as a starting point for chain control by analogy to the bulk design.
Solve entrained gas loss from the propane balance. Recover the rest by
pressure separation and recycle. ASSUMED all residual gas leaves the
powder in a low-pressure bin with an equal order of nitrogen (20 kg/t,
roughly one sweep mass per mass of trapped gas). Route the mixed vent
to flare. Stripping efficiency, actual purge and flare support fuel are OPEN.

## D-003 Thermal and pressure basis

All values here are ASSUMED screening choices. Bed 348 K within the
patent's elevated temperature regime, 1.5 MPa absolute to keep gas dense
while favouring dry return. Allow 70 kPa head for distributor, bed and
loop. Estimate compressor work by ideal gas volume times head at 75%
efficiency for a large machine. Take 2400 kJ/kg heat release for gaseous
feed (order of the bulk design's 2 MJ/kg plus 0.4 MJ/kg vaporisation
allowance). Circulate 40 kg/kg for about 30 K rise at 2 kJ/kg/K
(light hydrocarbon gas approximation). Cooler rejects reaction and shaft
heat. Ignore fresh feed sensible heat and chain-end heat. Use water
298–308 K for a nominal 10 K tower range. Bed velocity, pressure loss,
dew point and real-gas duty require verification.

S1 matches liquid S23 from propylene-pdh-1 at 313 K and 1.8 MPa.
After pressure letdown, E102 supplies vapour S11 at 318 K and 1.6 MPa.
Assign the same ASSUMED 400 kJ/kg to the entire fresh C3 stream,
treating trace propane like propylene and neglecting sensible heat.
Use 450 kPa(a) LP steam for E102 and for the purge jacket at 40 kWh/t to offset
letdown and desorption and warm the sweep. Allow 160 kWh/t extrusion
and 30 kWh/t cutting and conveying by analogy to the same pellet finish
in polypropylene-1 D-009. Assign extrusion work to pellet cooling,
neglecting sensible differences and drive losses. Temperatures and
pressures outside the loop are nominal warm powder, near-ambient pellets
and declining pressure to the flare header. No rigorous energy closure.

## D-004 Inventory

[Plastics Europe, Eco-profile of Polyolefins, January 2026](https://plasticseurope.org/wp-content/uploads/2026/03/PE-and-PP.zip),
PDF pp. 6 and 9, motivates a kg of resin at the factory gate with upstream
supply included. Use only its boundary guidance. The foreground ends at
pellet discharge and flare transfer. Atlas links PDH propylene, hydrogen,
ASU nitrogen and shared services. Include feed vaporisation here.
The LPS exchange combines E102 (Q4) and V201 (Q2).
No credits. Flare treatment is a screening proxy. Construction, packaging,
fugitives, abatement performance and auxiliary loads remain OPEN.

## D-005 Cross-checks and open inputs

Molar masses use the IUPAC 2021 abridged weights as in
[bulk PP materials](../polypropylene-1/process/materials.yaml).
On a kg basis the circulated gas has 0.94996 propylene, 0.05 propane
and 0.00004 hydrogen. With the component molar masses this is about
42.1 kg/kmol. At 318 K, thermo 0.6.1 VaporPressure (HEOS_FIT) gives
1.837 MPa for propylene and 1.529 MPa for propane. An ideal dew check
at the cold recycle outlet gives 1.55 × (0.952/1.837 + 0.048/1.529)
≈ 0.85, below unity. Hydrogen is treated as noncondensing. The result
supports dry recycle at screening level. Verify with a mixture model.

[US10487247B2](https://patents.google.com/patent/US10487247B2/en),
description paragraph 0162, gives 2009 kJ/kg for propylene in its
polymerisation discussion. Its rounded imperial figure converts to
2093 kJ/kg. Treat 2 MJ/kg as an approximate condensed-feed baseline
only. D-003 adds an ASSUMED latent heat allowance on the scale of a
light liquefied gas. At 38,264 kg/h, E102 requires 4.25 MW, or
113.4 kWh/t of pellets. E101 still rejects the full gas-feed reaction
heat plus compressor work. The latent contribution to reaction heat
uses reacted propylene mass, while E102 heats even the C3 lost to flare.
The uncertainty in latent heat carries into cooler and circulation
sizing. The calculated compressor work of 1.78 MW raises the cycle gas
by roughly 2 K on the same constant heat capacity basis.

For each kg of fresh C3, 0.001/0.05 kg of trapped gas must leave to
remove the incoming propane. Net repeat mass is therefore
0.999 − 0.02 × 0.94996 kg. Including the recycled propylene gives
a single-pass conversion of about 2.56%. The vent contains roughly
0.43 kg fossil carbon per kg after nitrogen dilution. Atlas uses the
nearest 45% oxidation proxy. No destruction efficiency is inferred.
