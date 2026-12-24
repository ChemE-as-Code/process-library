cheme-as-code-atlas-fxr-open: the ChemE-as-Code Process Atlas LCI database in EcoSpold 2 (ecoSpold02) format.

datasets/: 10 single-output unit processes (allocated, attributional cut-off), one file per activity, named <activity id>_<product id>.spold.
MasterData/: the products (intermediate exchanges), elementary exchanges (biosphere3 UUIDs), units, geographies, compartments and activity names they use.
Open background variant (ADR 0052): every input links inside the archive; elementary flows are biosphere3 flows (the FEDEFL flows of the open variant, back through lci/flows/fedefl-crosswalk.yaml, ADR 0060).
Plain bw2io (SingleOutputEcospold2Importer) reads the open variant only: unzip this archive first, point the importer at the datasets/ folder and have biosphere3 in the project (bw2io.create_default_biosphere3()).
System model: attributional, cut-off; methodology 1.1.0; library commit fixture.

Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Attribution: Cite the Process Atlas paper (in preparation, 2026), by Artur M. Schweidtmann and Jana M. Weber, and the ChemE-as-Code Process Atlas LCI database version fxr.
Documentation: https://github.com/ChemE-as-Code/process-library (docs/using-the-lci-database.md, lci/README.md).
