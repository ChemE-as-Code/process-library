cheme-as-code-atlas-fxr: the ChemE-as-Code Process Atlas LCI database in EcoSpold 2 (ecoSpold02) format.

datasets/: 4 single-output unit processes (allocated, attributional cut-off), one file per activity, named <activity id>_<product id>.spold.
MasterData/: the products (intermediate exchanges), elementary exchanges (biosphere3 UUIDs), units, geographies, compartments and activity names they use.
Default variant: the background inputs are NAMED (ecoinvent 3.11 cut-off's activity, reference product and location in the comment), NOT LINKED (no activityLinkId): map them to your own ecoinvent in your tool. A tool that drops inputs without a link (bw2io's EcoSpold2 importer does, and then reports none unlinked) gives silently low results: do not import this variant with plain bw2io; use the Brightway installer (cheme_as_code_lci.install, which links them) or the open variant. An input your background models as a waste treatment must be mapped to the waste flow as an output (the installer flips its sign).
Plain bw2io (SingleOutputEcospold2Importer) reads the open variant only: unzip this archive first, point the importer at the datasets/ folder and have biosphere3 in the project (bw2io.create_default_biosphere3()).
System model: attributional, cut-off; methodology 1.1.0; library commit fixture.

Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Attribution: Cite the Process Atlas paper (in preparation, 2026), by Artur M. Schweidtmann and Jana M. Weber, and the ChemE-as-Code Process Atlas LCI database version fxr.
Documentation: https://github.com/ChemE-as-Code/process-library (docs/using-the-lci-database.md, lci/README.md).
