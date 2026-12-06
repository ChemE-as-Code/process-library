# P&ID sheets

DEXPI 2.0.1 in pyDEXPI's YAML notation, two files per sheet: `<sheet>.dexpi.yaml` (the
conceptual model) and `<sheet>.drawing.dexpi.yaml` (its drawing). They were written from the
DEXPI XML sheets with `cheme pid yaml export` (the model read back equals the XML's under
pyDEXPI's `id_diff`); `cheme pid yaml import` writes DEXPI XML again for tools that need it.
`cheme validate`, `cheme render` and the viewer read them; `cheme fmt`, `show` and the authoring
commands work on DEXPI XML only. Start a new sheet with the `pid-draft` skill (XML), then export it.
