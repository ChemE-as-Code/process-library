# P&ID sheets

One sheet per pair of files in pyDEXPI's YAML notation: the model `P-0N.dexpi.yaml` and its
drawing `P-0N.drawing.dexpi.yaml`. They were DEXPI 2.0.1 XML until 2026-12-10, converted
without change by `cheme pid yaml export --replace` (ADR 0094 of cheme-as-code).

`cheme validate`, `render` and the viewer read the YAML. The text-level tools (`cheme fmt`,
`show`, `copy`, `move`, `rename`, `set`, `fragment`, the authoring API and the scripts in
`scripts/`) edit XML only: to edit a sheet with them, write it as XML with
`cheme pid yaml import pid/P-0N.dexpi.yaml`, edit that, and make it the sheet again with
`cheme pid yaml export --replace pid/P-0N.xml`. Start a new sheet with the `pid-draft` skill.
