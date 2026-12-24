"""Writes process/materials.yaml of nitromethane-1 (provenance script, DESIGN.md D-004).
Input: the JSON of `cheme chemistry thermo 74-98-6 7697-37-2 7732-18-5 75-52-5 79-24-3 79-46-9 108-03-2 75-07-0 50-00-0 67-64-1 124-38-9 10102-43-9 10024-97-2 7727-37-9 7782-44-7 74-82-8 --fit 298.15,800 --json`.
Run: python scripts/gen_materials.py thermo.json process/materials.yaml"""
import json, sys, yaml
th = {e['cas']: e for e in json.load(open(sys.argv[1], encoding='utf-8'))}
comps = [
 ("C3H8","Propane","74-98-6",231.04),("HNO3","Nitric acid","7697-37-2",356.15),("H2O","Water","7732-18-5",373.12),
 ("NM","Nitromethane","75-52-5",374.34),("NE","Nitroethane","79-24-3",387.25),("NP2","2-Nitropropane","79-46-9",393.35),
 ("NP1","1-Nitropropane","108-03-2",404.35),("ACH","Acetaldehyde","75-07-0",293.95),("FA","Formaldehyde","50-00-0",254.0),
 ("ACET","Acetone","67-64-1",329.22),("CO2","Carbon dioxide","124-38-9",194.67),("NO","Nitric oxide","10102-43-9",121.4),
 ("N2O","Nitrous oxide","10024-97-2",184.7),("N2","Nitrogen","7727-37-9",77.36),("O2","Oxygen","7782-44-7",90.19),
 ("CH4","Methane","74-82-8",111.66)]
out = ["""# Components and templates of nitromethane-1 (DESIGN.md D-004). Schema cheme/process/v1 (`cheme schema
# process-materials`). molar_mass in kg/kmol, normal_boiling_point in K at 101.325 kPa.
# Ideal-gas and critical data: `cheme chemistry thermo <CAS> --fit 298.15,800` (the `chemicals`
# package: ATcT/CRC formation enthalpies, CRC/Yaws entropies, heat capacities fitted to thermo's
# TRC ideal-gas correlations; ADR 0037 of the library: package values, named, no table copied).
# Normal boiling points: the `chemicals`/`thermo` packages (Tb); formaldehyde and the nitroalkane
# boiling points are package values. Formaldehyde is carried as the monomer gas/solute (the
# aqueous hydrates and polymers are not modelled, D-005).
schema: cheme/process/v1
kind: materials
components:"""]
for i,n,cas,tb in comps:
    e = th[cas]
    ig = e['ideal_gas']; cr = e['critical']
    out.append(f"  - id: \"{i}\"\n    name: {n}\n    formula: \"{e['formula']}\"\n    cas: {cas}\n    molar_mass: {e['molar_mass']}\n    normal_boiling_point: {tb}")
    out.append(f"    critical: {{Tc: {cr['Tc']}, Pc: {cr['Pc']}, omega: {cr['omega']}, provenance: given, source: \"{cr['source']}\"}}")
    out.append(f"    ideal_gas: {{dHf_298: {ig['dHf_298']}, S_298: {ig['S_298']}, cp_R: {ig['cp_R']}, temperature_range: [298.15, 800.0], provenance: given, source: \"{ig['source']}\"}}")
T = {
 "acid": ["HNO3","H2O"], "propane": ["C3H8"], "water": ["H2O"],
 "recycle": ["C3H8","CO2","NO","N2O","N2"],
 "feed": ["C3H8","HNO3","H2O","CO2","NO","N2O","N2"],
 "rxn": ["C3H8","HNO3","H2O","NM","NE","NP2","NP1","ACH","FA","ACET","CO2","NO","N2O","N2"],
 "gas": ["C3H8","CO2","NO","N2O","N2"], "liquid": ["H2O","NM","NE","NP2","NP1","ACH","FA","ACET"],
 "air": ["N2","O2"], "absin": ["C3H8","CO2","NO","N2O","N2","O2","H2O"], "absout": ["C3H8","CO2","NO","N2O","N2","O2","H2O","HNO3"],
 "ventpre": ["C3H8","CO2","NO","N2O","N2","O2"],
 "oxin": ["C3H8","CO2","NO","N2O","N2","O2","H2O","NM","NE","ACH","FA","ACET"],
 "vent": ["C3H8","CO2","NO","N2O","N2","O2","H2O"],
 "natural_gas": ["CH4"], "burner": ["CH4","N2","O2","H2O","NM","NE","ACH","FA","ACET"], "flue_gas": ["CO2","H2O","N2","O2","CH4"]}
out.append("templates:")
titles = {"recycle":"Recovered propane with its inerts","oxin":"Vent oxidiser inlet","acid":"Nitric acid solution","propane":"Propane","rxn":"Reactor feed and effluent","feed":"Reactor feed","gas":"Quench gas","liquid":"Organic and aqueous liquids",
 "air":"Air (dry)","absin":"NOx absorber inlet","absout":"NOx absorber outlet","ventpre":"Absorber vent gas","vent":"Oxidiser vent gas","natural_gas":"Natural gas (as methane, D-007)","burner":"Heater fuel and air","flue_gas":"Heater flue gas","water":"Process water"}
for k,v in T.items():
    out.append(f"  - {{id: {k}, title: \"{titles[k]}\", components: [{', '.join(chr(34)+x+chr(34) for x in v)}]}}")
out.append("""# property_method is a placeholder until `cheme process props --fill` records the method; no packaged
# method covers the nitroalkane/water/propane three-phase quench (D-005, D-006).
property_method:
  adapter: thermo
  status: placeholder""")
open(sys.argv[2],'wb').write(("\n".join(out)+"\n").encode('utf-8'))
