# Process library by [<img src=".github/readme/pi-research-logo-white.png" alt="Process Intelligence Research" height="40">](https://www.pi-research.org/)

<p align="center">
  <a href="https://cheme-as-code.org"><img src=".github/readme/atlas-og-default.png" alt="Process Atlas" width="720"></a>
</p>

<p align="center">
  <a href="https://cheme-as-code.org"><img src="https://img.shields.io/badge/Home_page-cheme--as--code.org-1f6feb" alt="Home page"></a>
  <a href="https://atlas.cheme-as-code.org"><img src="https://img.shields.io/badge/Process_Atlas-atlas.cheme--as--code.org-0b7285" alt="Process Atlas"></a>
  <a href="https://docs.cheme-as-code.org"><img src="https://img.shields.io/badge/Docs-docs.cheme--as--code.org-6f42c1" alt="Docs"></a>
  <a href="LICENSE-DATA"><img src="https://img.shields.io/badge/Data-CC_BY_4.0-lightgrey" alt="Data licence: CC BY 4.0"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Code-AGPL--3.0--or--later-blue" alt="Code licence: AGPL-3.0-or-later"></a>
  <img src="https://img.shields.io/badge/Python-3.12%20%7C%203.13%20%7C%203.14-3776ab" alt="Python 3.12, 3.13, 3.14">
  <a href="https://github.com/ChemE-as-Code/process-library/actions/workflows/validate.yml"><img src="https://github.com/ChemE-as-Code/process-library/actions/workflows/validate.yml/badge.svg" alt="Validate"></a>
  <a href="https://github.com/ChemE-as-Code/process-library/actions/workflows/docs.yml"><img src="https://github.com/ChemE-as-Code/process-library/actions/workflows/docs.yml/badge.svg?event=pull_request" alt="Docs build"></a>
  <img src="https://img.shields.io/badge/status-research_preview-orange" alt="Status: research preview">
</p>

> **AI-generated research output, not engineering advice.** These designs were produced by AI
> coding agents (Claude Code) under human direction and are checked by automated tools; they
> have had no independent human review. They are not approved for construction, operation,
> procurement or safety decisions and come with [no warranty](LICENSE-DATA). Check the design
> maturity and review status in each process's `process.yaml` before relying on any number.

<p align="center">
  <img src=".github/readme/demo.gif" alt="Screen recording: the brief an AI agent got, the ammonia design from the library and the footprint from ASU-1" width="720"><br>
  <em>Ammonia design from the library, footprint from ASU-1. AI-generated research output, concept stage.</em>
</p>

<!-- counts: written by scripts/readme_counts.py; do not edit by hand -->
More than 300 processes and more than 200 recorded agent runs, in more than 40 of them, for over
US$500 of recorded agent cost; all but one at concept stage, which is at screening, none
independently reviewed. The figures count recorded runs only (`processes/*/runs/*/run.yaml`), with
costs as the runs reported them, and agent work outside a recorded run is not included. They are
written from the repository by `scripts/readme_counts.py`, which states them in round numbers
because an unattended run adds processes faster than an exact count could be kept true; `python
scripts/readme_counts.py --count` prints the exact figures.
<!-- /counts -->

## Overview

The process library is a collection of more than 300 chemical processes kept as code, from air
separation, ammonia and methanol to chlor-alkali, sulfuric acid and the utilities a plant needs. Each
process is one folder with a manifest, `process.yaml`: what goes in, what comes out, how far the design
is taken and who has reviewed it. Most folders are also ChemE-as-Code engineering projects,
checked by the `cheme` toolkit: each has a block and a process flow diagram in the DEXPI exchange
standard, a flowsheet and an equipment list; the most advanced (`asu-1`, `ammonia-1`) also have
P&IDs and a 3D layout. The [home page](https://cheme-as-code.org) explains what "chemical
engineering as code" means.

The library is the source of the [Process Atlas](https://atlas.cheme-as-code.org) (a preview;
it shows the processes marked public, which is all of them, as unreviewed research output), which links the processes through the chemicals
they make and use. From the same files it builds open life cycle inventory (LCI) datasets for
[Brightway](https://docs.brightway.dev) and openLCA. All of it is plain text in git, so every
change is reviewed and versioned. This is research software
in active development.

<p align="center">
  <img src=".github/readme/atlas.png" alt="A process page of the Process Atlas" width="820">
</p>

## Features

- **One folder per process**: 295 engineering projects (`plant.yaml`), among them the ten library
  utilities (steam, combined heat and power, cooling water, chilled water, ice water, glycol brine
  at two temperatures, instrument air, wastewater treatment, flaring); REFERENCE.md lists them.
  The [A2/O wastewater example](processes/wwtp-a2o/) runs a dynamic treatment flowsheet with QSDsan.
- **A manifest per process** (`process.yaml`, with a JSON Schema): families mapped to the ISIC
  Rev. 4 and NACE Rev. 2 industry classifications, and separate fields for design maturity and
  review status.
- **A chemicals registry** with CAS, InChIKey and ChEBI identities and product grades; it links
  the processes to each other in the Atlas.
- **LCI database builds**: a Brightway workbook, an openLCA JSON-LD package and a file for
  Brightway's `multifunctional` package (the last two keep the unallocated multi-output
  datasets), plus a one-call Brightway installer (`python/`). Background data (e.g. ecoinvent)
  are referenced by name; no licensed data are shipped.
- **Markets and regional scenarios**: supply chains per product and region, and one design
  assessed against several regional backgrounds without copying its folder.
- **Benchmarks** per process family, with reference ranges from cited open sources.
- **Continuous checks**: CI validates every plant with `cheme`, runs the tests and builds the
  catalog and the LCI database; only processes marked public enter the public build.

## Quick start

The [Process Atlas](https://atlas.cheme-as-code.org) shows the published processes. To open
every plant of the library in the ChemE-as-Code Viewer on your own machine (`cheme serve` in
library mode, core 1.1.0 or later), you need [uv](https://docs.astral.sh/uv/) and Node.js.
core is still a private repository: until it opens, the install below needs read access to it.
core installs pyDEXPI from PyPI.

```sh
git clone https://github.com/ChemE-as-Code/core.git && uv tool install './core[serve]'
(cd core/viewer && npm install && npm run build)
git clone https://github.com/ChemE-as-Code/process-library.git && cd process-library
cheme serve --repo . --ui ../core/viewer/dist   # http://127.0.0.1:8765, each plant under /p/<id>/
```

To work on one process, run `cheme` in its folder (`cd processes/asu-1`). The agent skills are not
in git: run `cheme skills update` once in a process folder after cloning, so that Claude Code finds
them there. To add a process, copy
`templates/process/` and follow [CONTRIBUTING.md](CONTRIBUTING.md).

## Documentation

- Technical documentation of the toolkit: [docs.cheme-as-code.org](https://docs.cheme-as-code.org).
  This library's methodology and governance pages are in [`docs/`](docs/) (an MkDocs site, built
  in CI but not yet published).
- Plain-language pages: [cheme-as-code.org](https://cheme-as-code.org) and the
  [Process Atlas](https://atlas.cheme-as-code.org).
- The full reference of this repository (paths, processes, builds, CI, repository size):
  [REFERENCE.md](REFERENCE.md). The reference sections of the earlier README now live there.
- Adding and publishing a process: [CONTRIBUTING.md](CONTRIBUTING.md). The LCI export:
  [lci/README.md](lci/README.md).

## Citation

The ChemE-as-Code paper is a preprint on arXiv. The Process Atlas paper is in preparation: its
title is a working title, and it has no DOI yet. If you
use the library, please cite the Process Atlas paper, and ChemE-as-Code for the toolkit. If you use
the LCI database, cite the Process Atlas paper (in preparation, 2026), by Artur M. Schweidtmann and
Jana M. Weber, and the database version. See also
[cheme-as-code.org/about/cite](https://cheme-as-code.org/about/cite/).

```bibtex
@misc{schweidtmann_process_atlas,
  author = {Schweidtmann, Artur M. and Weber, Jana M.},
  title  = {Process Atlas: an open, git-native, reproducible library and life cycle inventory of chemical processes (working title)},
  url    = {https://atlas.cheme-as-code.org},
  year   = {2026},
  note   = {in preparation}
}

@misc{schweidtmann_cheme_as_code,
  author = {Schweidtmann, Artur M.},
  title  = {{ChemE-as-Code}: An Open-Source Platform for Agentic {AI} in Chemical Engineering},
  year   = {2026},
  eprint = {2611.07947},
  archivePrefix = {arXiv},
  doi    = {10.48550/arXiv.2611.07947},
  url    = {https://doi.org/10.48550/arXiv.2611.07947}
}
```

## Contributors

| | Name | Role |
|---|---|---|
| <img src=".github/readme/schweidtmann.jpg" alt="Artur M. Schweidtmann" width="50"> | [Artur M. Schweidtmann](https://www.pi-research.org/author/artur-schweidtmann/) ([LinkedIn](https://www.linkedin.com/in/schweidtmann/)) | ChemE-as-Code and Process Atlas (principal investigator); Process Intelligence Research, Department of Chemical Engineering, Delft University of Technology |
| <img src=".github/readme/weber.jpg" alt="Jana M. Weber" width="50"> | Jana M. Weber | Process Atlas; Delft Bioinformatics Lab, Department of Computer Science, Delft University of Technology |
| <img src=".github/readme/alimin.png" alt="Achmad A. Alimin (Angga)" width="50"> | Achmad A. Alimin (Angga) | Safety and HAZOP; layout STL export; Process Intelligence Research, Department of Chemical Engineering, Delft University of Technology |
| <img src=".github/readme/rupprecht.jpg" alt="Sophia Rupprecht" width="50"> | Sophia Rupprecht | Inherited thermodynamic model selection, phase calculations, units and skills; design case study; Process Intelligence Research, Department of Chemical Engineering, Delft University of Technology |
| <img src=".github/readme/elise.jpg" alt="Elise van Voorbergen" width="50"> | [Elise van Voorbergen](https://www.pi-research.org/people/elise-van-voorbergen/) | Inherited reaction identification, kinetics retrieval, filtering and unit conversion |

Everyone who contributes is credited in the git history: see the
[contributors of this repository](https://github.com/ChemE-as-Code/process-library/graphs/contributors).

## License

The process data and designs are licensed under [CC BY 4.0](LICENSE-DATA), unless a process
states otherwise in its `process.yaml`; third-party data keep their own terms. The code (scripts,
schemas and tests) and the skills and scripts inside process folders are licensed under
[AGPL-3.0-or-later](LICENSE). The one exception is the small LCI data installer in `python/`, which
is under the [MIT License](python/LICENSE) so that you can use it in any workflow.
Copyright (C) 2026 Artur Schweidtmann; TU Delft disclaims copyright interest (see [NOTICE](NOTICE)).

## Contact

Questions, or working with industry: Artur Schweidtmann,
[a.schweidtmann@tudelft.nl](mailto:a.schweidtmann@tudelft.nl). Ways to collaborate:
[pi-research.org/industry](https://www.pi-research.org/industry/) and
[cheme-as-code.org/about](https://cheme-as-code.org/about/#contact).
