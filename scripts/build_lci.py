# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml>=6", "jsonschema>=4.23", "openpyxl>=3.1", "olca-schema==2.6.2", "scipy>=1.11"]
# ///
"""Build the Atlas LCI export: a Brightway foreground database from a process library.

Input, per process (``processes/<id>/``): core's unallocated LCI datasets (``kind:
lci_dataset``; schema ``cheme/lci_dataset/v2``, and the v1 files), ``lca/dataset.yaml`` of a plantcode project (``cheme assess lca --write``),
a design case's own ``lca/datasets/<dataset id>-<case>.yaml`` beside it (``--write --case``, ADR 0034: its
activities are named ``<title>, case <case>``) and any hand-written ``lca/datasets/*.yaml`` of a
manifest-only process; ``process.yaml`` for the
title, maturity and the chemical slug of each inventory key; ``lca/lca.yaml`` for the study's
allocation and functional unit. Linking comes from ``lci/mappings.yaml`` (library root, else the
process library's own beside this script; schema ``schemas/lci-mappings.schema.json``), the shared
vocabulary, merged with each process's own exchange overrides in
``processes/<id>/lca/mappings.yaml`` (schema ``schemas/lci-process-mappings.schema.json``; the
same exchange in both is an error, ADR 0022); the
latest check of its background names against a licensed background (``lci/mapping-checks/``,
``check_mappings.py``) is recorded in ``datapackage.json`` (``brightway.background_check``). YAML files only:
chemeascode is never imported, except ``foundation.units`` for the benchmark unit conversion
(``benchmarks.convert``) and ``lca.cutoff`` for the cut-off criteria (``cutoff_results``), both
lazily.

Output (``--out``; ``<out>/lci/`` is replaced):

- ``lci/cheme-as-code-atlas-<version>.xlsx``: one Brightway database in bw2io's ExcelImporter
  format (``bw2io.ExcelImporter``; layout as bw2io's ``data/examples/example.xlsx``): a
  ``Database`` section, then per activity its metadata rows and an ``Exchanges`` table.
- ``lci/cheme-as-code-atlas-<version>-olca-jsonld.zip`` (openLCA JSON-LD) and
  ``lci/cheme-as-code-atlas-<version>-multifunctional.json`` (Brightway ``multifunctional``): the
  unallocated multi-output datasets, written by ``export_formats.py`` from the same activities; the
  JSON-LD package carries its unit groups and flow properties and, in the open variant, the IPCC AR6
  method, so it imports into an empty openLCA database and calculates (ADR 0064);
- ``lci/cheme-as-code-atlas-<version>-ecospold2.zip``: the same activities in EcoSpold 2 (ecoSpold02),
  one ``.spold`` per activity with ``MasterData/``, elementary flows by biosphere3 UUID in both
  variants (``export_ecospold2.py``, ADR 0065);
- the open variant only: ``lci/cheme-as-code-atlas-<version>-open-lcia-results.csv``, the cradle-to-gate
  IPCC AR6 GWP100 and GWP20 of every activity with its data quality, sources and flags, from one sparse
  solve of the linked database (``lci_results.py``, ADR 0066): computed results, in no entry (ADR 0015);
- ``lci/datapackage.json``: version, library commit, per process its title, maturity, data and
  factor status, allocation, functional unit and activities; and ``activities``, per exported
  activity what its Atlas page shows (exchanges per reference unit with provenance, pedigree and
  link targets, header metadata, allocation, closure, citation, downloads; ``lci_activities.py``), and
  its data quality rating over the supply chain, weighted by GWP100 shares (``lci_results.py``, ADR 0076);
- ``lci/benchmarks.json``: every KPI result of the build with its allocated value and the counts
  by status (``benchmarks.report``, docs/benchmarks.md), the stored report of the comparison
- ``lci/gaps.json``: the mapping gaps per process (below), always
  written (``count`` 0 without gaps);
- ``lci/index.json``: the summary the Atlas reads (files with size, sha256, format and format
  version, activities per process, caveats, the preliminary processes and, ADR 0039, the
  ``estimated`` ones with their ``estimates`` count).
- with ``--previous <dir>`` (an earlier build): ``lci/changes.json`` and ``lci/CHANGES.md``, the
  change report per dataset and activity (exchanges added, removed and changed) with the delta of
  a reference impact set per activity (``reference_impacts.py``: core's packaged IPCC 2021 GWP100
  on the Atlas foreground, no background; the report states what that leaves out).

Modelling rules (``docs/system-model.md``; also written into every activity's ``comment``):

- one system model per build: attributional cut-off (``system_model`` in the mappings). A
  cut-off build has no avoided-burden credits: an exchange mapped to ``cutoff_exclusions`` is
  left out with its decision, and a negative technosphere exchange is refused.
  ``--system-model substitution`` builds the labelled variant
  ``cheme-as-code-atlas-<version>-substitution`` with the credits of ``substitution:``;
- one single-output activity per co-product, 1 unit of it, allocated by the hierarchy: the
  curated rule of ``allocation:`` in the mappings, else the study's (``lca/lca.yaml``) or the
  dataset's method when it fits the WBCSD price-ratio rule or states its ``allocation.deviation``;
  otherwise a finding (``--strict`` fails). The unallocated multi-output form is in the
  JSON-LD and multifunctional files (``export_formats.py``), not in the workbook;
- the v2 contract: a ``resource`` exchange and an emission are biosphere exchanges
  identified by the biosphere3 UUID of their ``flow:`` identity (``atlas flow uuid``), name and
  categories as fallback; units are brought to one per kind (g, t to kg ...) or refused when
  Brightway has none (ea*h, ea*a); the pedigree is exported (``atlas pedigree``) with
  the lognormal it implies when the exchange has no distribution of its own; a dataset's version,
  methodology version, review, valid_until, system model and ``superseded_by`` (a deprecated
  dataset stays in the database with a pointer) are read, and its rating from ``lca/manifest.json``;
- construction, maintenance, transport and end of life are technosphere inputs per unit of
  product, as core's dataset already spreads them over the plant's life;
- free inputs (ambient air) and free pass-through emissions are not exported (see mappings);
- a technosphere amount is the quantity of the linked activity's reference product, as in
  core's study; the installer flips the sign for a treatment activity (production -1). An
  exchange override that links an Atlas product (``dataset:``) with a ``content: {component,
  fraction}`` counts that component of the product, a mixture (ADR 0043): the fraction is checked
  against the product's stated composition (``CONTENT_TOLERANCE``), the exchange's own stated
  composition must be the component alone, and the exported amount is 1/fraction kg of the
  product per kg counted (``atlas content`` says so);
- an estimate proxy (``proxies:`` with a ``basis``, ADR 0039) stands for a substance no library
  process makes by background entries and library products (``dataset: {path, product}``, linked
  inside the Atlas with their check); its mass on a mass or stoichiometric basis must be 1 kg per
  kg, a missing product, an unchecked ``content`` (one its product's composition does not state,
  or one on a background ``use:`` input, which states none: the schema refuses that) and a
  circular link are refused, a library producer of its ``chemical`` is linked instead when the
  build has one (an advisory; also when the proxy is refused or unavailable in the build), and
  every exchange linked to it is
  marked (``atlas proxy``, ``atlas estimate``, ``atlas estimates``, an ``ESTIMATE`` comment line)
  with its technological pedigree raised to ``ESTIMATE_TECHNOLOGY_SCORE`` and its dataset's
  ``data_quality`` recomputed (``proxy_penalty``), and listed per process (``datapackage.json``
  ``processes[].estimates``, ``index.json`` ``estimated``, the catalog's ``lci_estimates``). A
  public build without a product it names makes the exchange a gap (unless a producer is linked);
- markets (``markets/<substance>.yaml``, ``markets.py``, docs/markets.md) are activities of the
  same database, code ``market:<product>:<region>``: their Atlas producers weighted by production
  volume or sourced shares, transport legs in ton kilometer and losses, per kg delivered;
- an input whose chemical another Atlas process produces names an Atlas activity too, so the
  installer can link it inside the Atlas (``prefer_atlas``): the market of the input's grade
  (``markets.choose``) by default, with the plant (a producer of the same registry grade first)
  beside it for pinning. A producer of another grade is refused. Every Atlas-to-Atlas link
  carries a compatibility check (grade, unit, system model, allocation, boundary), written into
  the workbook (``atlas check``) and ``datapackage.json`` (``atlas_links``); a link at a plant
  gate because no market of the grade exists is a warning;
- regions (ADR 0059): every regional fallback walks the hierarchy of ``lci/regions.yaml``
  (``regions.py``: country -> region -> GLO), written into the workbook (``atlas regions``). An
  Atlas input (and a pinned one) names the regional markets of its product (``atlas markets``,
  ``atlas market fallback``) so that ``install(location=...)`` links the market of the install
  location; ``atlas_links[].region`` gives the region requested and used and the reason of a
  fallback, ``regions`` the tree and the counts;
- a product's reference product is its registry grade's name when its flow has one
  (``registry.flow_grade``), else the substance's name with the exchange title; activity codes do
  not depend on it. ``datapackage.json`` activities carry ``chemical`` and ``grade``;
- each product's study ``exergy`` and ``energy`` are checked against the registry
  (``property_checks``, recorded per dataset in ``datapackage.json``); a mismatch over 2 %
  without a ``properties_reason`` is a warning;
- each dataset's KPIs of the benchmark registry (``benchmarks/<family>.yaml``, ``benchmarks.py``)
  are evaluated and recorded per dataset in ``datapackage.json`` (``benchmarks``): a value outside
  its reference range without an ``out_of_range_reason``, a KPI not evaluated (a unit conversion
  needs core's ``foundation.units``) and, in a library with a ``benchmarks/`` folder, a public
  process with fewer than two KPIs are warnings.
- the cut-off criteria (docs/system-model.md section 4) of a dataset that records its cut flows
  (``cutoff:``) are checked with core's ``lca.cutoff`` and recorded per dataset in
  ``datapackage.json`` (``cutoff``): a cut flow at or above 1 % of the input mass, the cut flows
  together at or above 1 %, a never-cut flow (precious or critical metal, high characterisation
  factor, heavy metal) and, without core installed, criteria not checked are warnings;

Errors (exit 1): ``chemicals/chemicals.yaml`` failing its schema or ``registry.check`` (checked
first, before any process is read), a benchmark file failing its schema or ``benchmarks.load``,
a market file failing its schema or ``markets.load``, a market whose supplier makes no activity of
its product, an unknown grade, a dataset that fails validation, an
allocation that cannot be exported. Warnings fail ``--strict``, except a public process with too
few benchmarked KPIs (``Report.advisories``, ADR 0026), which stays a warning.

Gaps (ADR 0022, ADR 0026): an exchange of any process, public or not, in any build, with no
technosphere mapping or no biosphere identity is neither an error nor a warning: it is reported (``Report.gaps``, ``gap:``
lines, ``lci/gaps.json``, ``datapackage.json`` ``processes[].gaps``, ``index.json`` ``gaps``) and
exported unlinked with its amount: no database, categories or Atlas alternative, column
``atlas gap``, the activity's ``atlas gaps`` and an ``UNLINKED`` comment line; never linked to a
guess, dropped or zero-filled. ``--strict`` does not fail on gaps.

Deterministic: sorted, no timestamps (the workbook's document properties and zip entry dates
are fixed), so two runs on the same input are byte-identical.

``--background open`` (ADR 0052) builds the open background variant
``cheme-as-code-atlas-<version>-open`` (cut-off only): every technosphere entry links its
``open:`` target at build time (an Atlas market or product, a proxy, or an open background
activity of ``lci/open/*.yaml``, schema ``lci-open-background.schema.json``, code ``open:<id>``
or ``open:<id>:<location>`` for one that follows the site, or an input-output estimate named by
``io:``, ADR 0062: labelled low resolution and counted apart), never an Atlas producer picked
automatically; an exchange whose entry or chain has no target is a gap of link ``open``
(``lci/gaps.json`` ``open``), which fails ``--strict`` in that variant. The default build ignores
``open:`` and is unchanged by it; every build checks the open files and targets.

``--public`` exports only the processes with ``publication.status: public`` (``publication.py``);
an input another, unpublished process makes is then not linked to it. The LCI carries no
characterisation factors, so placeholder factors stay a caveat, as in the preview build.

    uv run build_lci.py --library ../process-library --out dist [--version 0.1.0] [--public]
        [--system-model substitution | --background open] [--previous <earlier build>]
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import io
import json
import math
import re
import shutil
import subprocess
import sys
import zipfile
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path, PurePath
from types import SimpleNamespace
from typing import Any

import yaml
from jsonschema import Draft202012Validator
from openpyxl import Workbook
from referencing import Registry, Resource

import benchmarks as bm
import check_mappings
import export_ecospold2
import export_formats
import lci_activities
import lci_flows
import lci_results
import markets as mk
import regions as rg
import reference_impacts
import registry as reg
from publication import is_public

HERE = Path(__file__).resolve().parent
#: a process's own exchange overrides, beside its LCI (ADR 0022)
PROCESS_MAPPINGS = Path("lca") / "mappings.yaml"
DATAPACKAGE_SCHEMA = "cheme-as-code/lci-datapackage/v1"
GAPS_SCHEMA = "cheme-as-code/lci-gaps/v1"
INDEX_SCHEMA = "cheme-as-code/lci-index/v1"
#: Schema strings of core's LCI dataset: v2 and the v1 files it still reads, which
#: declared the LCA files' id (``cheme/lca/v1``, and ``plantcode/lca/v1`` before the rename).
DATASET_SCHEMAS = ("cheme/lci_dataset/v2", "cheme/lca/v1", "plantcode/lca/v1")
#: Inventory units of core's datasets (``foundation.units.LCI_UNITS``) -> (the unit the export
#: counts the quantity in, factor to it). The export's units are the keys of ``BW_UNITS``.
UNIT_SCALING = {
    "kg": ("kg", 1.0),
    "g": ("kg", 0.001),
    "t": ("kg", 1000.0),
    "kWh": ("kWh", 1.0),
    "MWh": ("kWh", 1000.0),
    "MJ": ("MJ", 1.0),
    "GJ": ("MJ", 1000.0),
    "m": ("m", 1.0),
    "km": ("m", 1000.0),
    "m2": ("m2", 1.0),
    "m2*a": ("m2*a", 1.0),
    "m2*year": ("m2*a", 1.0),  # how the crosswalk writes biosphere3's unit
    "m3": ("m3", 1.0),
    "L": ("m3", 0.001),
    "ea": ("ea", 1.0),
    "tkm": ("tkm", 1.0),
    "kBq": ("kBq", 1.0),
    # biosphere3 and bw2io count gas volumes at a reference state in these units (e.g. Gas, natural in
    # Sm3); the reference state is core's (Nm3: 0 C, 1.01325 bar) and is not converted here
    "Nm3": ("Nm3", 1.0),
    "Sm3": ("Sm3", 1.0),
}
#: Units of core's table that Brightway has no counterpart for. Refused, with the reason.
UNSUPPORTED_UNITS = {
    "ea*h": "item-hours (rented equipment) have no Brightway unit; state the equipment's share as items (ea) or its burden in a background activity",
    "ea*a": "item-years have no Brightway unit; state the equipment's share as items (ea) or its burden in a background activity",
}
#: The export's units -> Brightway unit names (core integrations/brightway.py; biosphere3 for the last two).
BW_UNITS = {
    "kg": "kilogram",
    "kWh": "kilowatt hour",
    "MJ": "megajoule",
    "m": "meter",
    "m2": "square meter",
    "m2*a": "square meter-year",
    "m3": "cubic meter",
    "ea": "unit",
    "tkm": "ton kilometer",
    "kBq": "kilo Becquerel",
    "Nm3": "normal cubic meter",  # bw2io units.py
    "Sm3": "standard cubic meter",
}
EXCHANGE_TYPES = ("product", "input", "output", "emission", "resource")
PEDIGREE_FACTORS = export_formats.PEDIGREE_FACTORS  # moved to export_formats: the EcoSpold2 writer splits the basic variance off with it
UUID = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")
KEY = re.compile(r"^[a-z][a-z-]*:[A-Za-z0-9_.\-]+$")
PROPORTIONAL = ("mass", "economic", "energy", "exergy", "shares")
#: Core marks an output whose components are counted by its emission:* exchanges this way.
RELEASED = "released to the environment"
DEFAULT_BACKGROUND = "ecoinvent-3.11-cutoff"
DEFAULT_BIOSPHERE = "biosphere3"
#: Version of docs/system-model.md: the methodology every dataset of a build is built under.
METHODOLOGY_VERSION = "1.1.0"
METHODOLOGY_DOCUMENT = "docs/system-model.md"
SYSTEM_MODELS = {
    "cutoff": "attributional, cut-off",
    "substitution": "attributional, substitution variant (avoided-burden credits at end of life)",
}
#: ADR 0052: the background profiles a build can link to. The default (None) links background
#: inputs by name to a licensed background chosen at install; ``open`` builds the labelled variant
#: ``cheme-as-code-atlas-<version>-open``, whose every input links inside the database: an Atlas
#: activity, a proxy or an open background activity (``lci/open/*.yaml``), the entry's ``open:``.
BACKGROUNDS = {"open": "open background profile: no licensed background; every input links inside this database (ADR 0052)"}
OPEN_SCHEMA = "cheme-as-code/lci-open-background/v1"
#: ADR 0052: a tripwire, not a proof (the rule: no open dataset may be derived from licensed data
#: or results). The schema allows only open licences; this refuses an open activity any of whose
#: texts (name, sources, citations, notes, the source of each input and flow) names a licensed
#: database or restricted terms, even to deny using it.
LICENSED_SOURCES = re.compile(
    r"ecoinvent|\bgabi\b|sphera|thinkstep|proprietary|all rights reserved|\beula\b|non-?commercial|\bCC[- ]?BY[- ]?(?:SA[- ]?)?NC\b",
    re.IGNORECASE,
)
#: ADR 0062: the input-output models whose values an open activity's ``input_output`` block may
#: carry (the model's name, the start of ``input_output.model``) -> the licence that allows it. A
#: model is added by a decision recorded in an ADR, never by spelling its name differently:
#: EXIOBASE 3.8 is CC BY-SA 4.0 (share-alike) and 3.9 on non-commercial with no redistribution of
#: its coefficients, and BONSAI's data licence is unconfirmed, so none of them is on the list.
IO_MODELS = {"USEEIO": "public domain (a work of the US EPA, 17 U.S.C. 105)"}
#: ADR 0062: how an exchange linked to an input-output estimate is labelled (its ``atlas check``)
IO_LABEL = "input-output estimate, low resolution: a sector average, not a process (ADR 0062)"
CHANGES_SCHEMA = "cheme-as-code/lci-changes/v2"  # v2: impact is an object (reference_impacts.py)
#: WBCSD (2014) rule, hierarchy step 3: economic allocation above this price ratio, else mass.
PRICE_RATIO = 5.0
#: Co-products below this share of the output mass do not enter the price-ratio decision.
MINOR_COPRODUCT = 0.01
#: The methods each curated rule of the hierarchy allows (lci/mappings.yaml allocation).
RULE_METHODS = {
    "physical-exergy": ("exergy",),
    "physical-energy": ("energy",),
    "economic": ("economic",),
    "mass": ("mass",),
    # step 4: the CO2 co-product gets a share of 0 of the main process; its conditioning is a
    # separate (subdivided) dataset, so only explicit shares can express it
    "co2-cutoff": ("shares",),
    "pcr": PROPORTIONAL,
    "deviation": PROPORTIONAL,
}
FIXED_TIME = datetime(2000, 1, 1)
EXCHANGE_COLUMNS = (
    "name",
    "amount",
    "unit",
    "type",
    "database",
    "reference product",
    "location",
    "categories",
    "uncertainty type",
    "loc",
    "scale",
    "comment",
    "atlas key",
    "atlas flow uuid",
    "atlas biosphere3 uuid",
    "atlas biosphere3 factor",
    "atlas split",
    "atlas pedigree",
    "atlas carrier",
    "atlas location rule",
    "atlas open fallback",
    "atlas activity",
    "atlas reference product",
    "atlas location",
    "atlas code",
    "atlas link",
    "atlas check",
    "atlas content",
    "atlas plant activity",
    "atlas plant reference product",
    "atlas plant location",
    "atlas plant code",
    "atlas plant check",
    "atlas markets",
    "atlas market fallback",
    "atlas pin fixed",
    "atlas proxy",
    "atlas estimate",
    "atlas gap",
    "atlas stand-in activity",
    "atlas stand-in reference product",
    "atlas stand-in location",
)
#: ADR 0039: the further-technological-correlation pedigree score (the fifth; the TfS TeR) an
#: exchange linked to an estimate proxy gets at least: "data on related processes or materials"
#: (ecoinvent data quality guideline, Weidema et al. 2013). A proxy stands for a substance by
#: other products, so the link is a related material, never the process under study.
ESTIMATE_TECHNOLOGY_SCORE = 4
#: ADR 0039: how far the inputs of a proxy on a mass or stoichiometric basis may sum from 1 kg
#: per kg on that basis (rounding of stated amounts).
PROXY_MASS_TOLERANCE = 1e-3
#: ADR 0039, ADR 0043: how far a ``content`` fraction may differ from the one the linked product's
#: composition states (rounding of the stated fraction).
CONTENT_TOLERANCE = 1e-4
#: core's ``lca.allocation.TAKEN``: an input taken from nature, counted by its components.
TAKEN = "taken from nature"
CAVEATS = (
    "No background data is included: link the database to the ecoinvent (or other) databases you "
    "are licensed for; background activities are referenced by name, reference product, unit and "
    "location only.",
    "The datasets are screening level (concept-stage flows and duties, about +/-30 %); check each "
    "process's maturity and review status before use.",
    "Screening proxies (code proxy:*) stand in where a dataset counts a flow in a unit the "
    "background has no activity for; their amounts are assumptions (see lci/mappings.yaml).",
    "Atmospheric pass-through emissions and the ambient air intake are not exported (curated "
    "decision in lci/mappings.yaml).",
)
#: ADR 0052: the first caveat of the open background variant, in place of CAVEATS[0].
OPEN_CAVEAT = (
    "Open background variant (ADR 0052): no licensed background is needed or linked. Every input links inside this database: an "
    "Atlas activity, a proxy or an open background activity (code open:*, lci/open/*.yaml, each with its data quality: screening or "
    "sourced). An input whose background entry has no open target yet is a gap (lci/gaps.json, link open): exported unlinked, so "
    "results are incomplete until the open profile is. Elementary flows are those of the US EPA's open Federal LCA Commons Elementary "
    "Flow List (FEDEFL, ADR 0060), each with the biosphere3 flow it stands for (atlas biosphere3 uuid); install() creates them and the "
    "IPCC AR6 GWP method (sheets elementary flows and method), or links biosphere3 instead with flows='biosphere3'."
)


class BuildError(Exception):
    """An input the builder cannot use; the message says where and why."""


class GapError(BuildError):
    """An exchange without a technosphere mapping or a biosphere identity: a gap, which makes the
    process's LCI preliminary (reported, the exchange exported unlinked), in every process and
    build (ADR 0022, ADR 0026). *link* is the link it lacks: ``technosphere`` or ``biosphere``.
    *unmapped* says that nothing names the flow (no mapping, no flow identity), as opposed to a
    link the build refuses (an output to a supply, a carrier outside its range): only the former
    can be a declared zero (ADR 0053)."""

    def __init__(self, message: str, link: str, unmapped: bool = False) -> None:
        super().__init__(message)
        self.link = link
        self.unmapped = unmapped


class OpenGap(GapError):
    """ADR 0052: in the open background variant, an exchange whose entry (or a link of its
    chain: a proxy's input, an open activity's input) has no ``open:`` target. A gap like any
    other (exported unlinked, ``lci/gaps.json``), with link ``open``; ``--strict`` fails on it in
    that variant. *missing* names the technosphere entries that lack a target."""

    def __init__(self, message: str, missing: frozenset[str]) -> None:
        super().__init__(message, "open")
        self.missing = missing


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    #: mapping gaps (ADR 0022, ADR 0026): neither errors nor warnings, so ``--strict`` does not
    #: fail on them; one entry per dataset exchange (``lci/gaps.json``)
    gaps: list[dict] = field(default_factory=list)
    #: the warnings that do not fail ``--strict``: a public process's benchmark gap (ADR 0026), a
    #: declared zero without a flow identity or mapping (ADR 0053)
    advisories: list[str] = field(default_factory=list)
    #: ADR 0053: exchanges of amount 0 without a mapping or flow identity, left out of the export;
    #: not gaps; one entry per dataset exchange
    declared_zeros: list[dict] = field(default_factory=list)
    #: exchanges linked to an estimate proxy (ADR 0039): neither errors nor gaps; one entry per
    #: dataset exchange (``datapackage.json`` ``processes[].estimates``, ``index.json`` ``estimated``)
    estimates: list[dict] = field(default_factory=list)
    #: ADR 0052, the open variant only: exchanges of markets without an open target (a transport
    #: leg, a route's proxy); those of datasets are in ``gaps`` with link ``open``
    open_other: list[dict] = field(default_factory=list)
    #: ADR 0052: technosphere entry -> the number of exchanges a missing open target leaves unlinked
    open_missing: dict[str, int] = field(default_factory=dict)

    @property
    def open_gaps(self) -> int:
        """The exchanges without an open target (ADR 0052): ``--strict`` fails on them in the open variant."""
        return sum(1 for g in self.gaps if g["link"] == "open") + len(self.open_other)

    def missing_open(self, failure: OpenGap) -> None:
        for tid in failure.missing:
            self.open_missing[tid] = self.open_missing.get(tid, 0) + 1

    def error(self, where: str, message: str) -> None:
        self.errors.append(f"{where}: {message}")

    def warn(self, where: str, message: str) -> None:
        self.warnings.append(f"{where}: {message}")

    def advise(self, where: str, message: str) -> None:
        self.warn(where, message)
        self.advisories.append(self.warnings[-1])

    @property
    def strict_failures(self) -> list[str]:
        return [w for w in self.warnings if w not in self.advisories]

    def gap(self, process: str, dataset: Dataset, exchange: dict, link: str, reason: str) -> None:
        entry = {"process": process, "dataset": dataset.data["id"], "path": dataset.path, "key": exchange["key"], "type": exchange["type"], "link": link, "reason": reason}
        if entry not in self.gaps:  # once per exchange, not per co-product
            self.gaps.append(entry)

    def estimate(self, process: str, dataset: Dataset, exchange: dict, pid: str, proxy: dict) -> None:
        """An exchange linked to an estimate proxy (ADR 0039), once per dataset exchange: what the
        catalog, ``datapackage.json`` ``processes[].estimates`` and ``index.json`` ``estimated``
        mark, so that no page shows a proxied chain as modelled."""
        entry = {"process": process, "dataset": dataset.data["id"], "path": dataset.path, "key": exchange["key"], "proxy": f"proxy:{pid}", "chemical": proxy["chemical"], "basis": proxy["basis"]}
        if entry not in self.estimates:  # once per exchange, not per co-product
            self.estimates.append(entry)


def _yaml(path: Path) -> Any:
    with path.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def _git(library: Path, *args: str) -> str | None:
    try:
        done = subprocess.run(["git", "-C", str(library), *args], capture_output=True, text=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return None
    return done.stdout.strip()


def _number(value: float) -> float:
    """12 significant digits: stable text, far below any data's precision."""
    rounded = float(f"{value:.12g}")
    return 0.0 if rounded == 0 else rounded


def _base_dir(name: str) -> Path:
    """schemas/ or lci/ beside this script (library-kit) or one level up (process-library/scripts)."""
    for base in (HERE, HERE.parent):
        if (base / name).is_dir():
            return base / name
    raise SystemExit(f"{name}/ not found beside the builder")


# --- inputs ----------------------------------------------------------------------------------


def _schema_problems(data: Any, name: str) -> list[str]:
    """*data* against ``schemas/<name>``; a ``$ref`` to the shared mappings schema resolves."""
    schemas = _base_dir("schemas")
    schema = json.loads((schemas / name).read_text(encoding="utf-8"))
    shared = json.loads((schemas / "lci-mappings.schema.json").read_text(encoding="utf-8"))
    registry = Registry().with_resource(shared["$id"], Resource.from_contents(shared))
    return [
        f"{'/'.join(map(str, e.absolute_path)) or '(root)'}: {e.message}"
        for e in sorted(Draft202012Validator(schema, registry=registry).iter_errors(data), key=lambda e: list(map(str, e.absolute_path)))
    ]


def load_mappings(path: Path) -> dict:
    data = _yaml(path) or {}
    problems = _schema_problems(data, "lci-mappings.schema.json")
    if problems:
        raise BuildError(f"{path}: " + "; ".join(problems))
    data.setdefault("proxies", {})
    data.setdefault("biosphere", {})
    data.setdefault("pass_through", {})
    data.setdefault("exchanges", {})
    data.setdefault("cutoff_exclusions", {})
    data.setdefault("allocation", {})
    substitution = data.setdefault("substitution", {})
    substitution.setdefault("technosphere", {})
    substitution.setdefault("proxies", {})
    for pid, proxy in [*data["proxies"].items(), *substitution["proxies"].items()]:
        # ADR 0056: a proxy may be its elementary flows alone (a combustion the dataset books as a consumable)
        proxy.setdefault("inputs", [])
        if proxy.get("emissions") and proxy.get("basis"):
            raise BuildError(f"{path}: proxies.{pid}: an estimate proxy (basis, ADR 0039) stands for a product by other products and has no emissions of its own (ADR 0056)")
    for pid, proxy in data["proxies"].items():
        credits = [_input_label(item) for item in proxy["inputs"] if item["amount"] < 0]
        if credits:
            raise BuildError(
                f"{path}: proxies.{pid}: negative input of {', '.join(credits)} is an avoided-burden credit; "
                "credits belong in substitution.proxies, never in the cut-off build"
            )
    for fid, entry in data["biosphere"].items():
        problem = _biosphere_entry_problem(entry)
        if problem:
            raise BuildError(f"{path}: biosphere.{fid}: {problem} (ADR 0055)")
        compartment, cas, _ = _biosphere_key(fid)
        if cas is None:
            continue
        if not _cas_valid(cas):
            raise BuildError(f"{path}: biosphere.{fid}: {cas} is not a CAS number (check digit)")
        if entry["flow"]["categories"][0] != COMPARTMENT_CATEGORY[compartment]:
            raise BuildError(f"{path}: biosphere.{fid}: the flow is to {entry['flow']['categories'][0]}, the key says {compartment} (ADR 0053)")
    for tid in data["cutoff_exclusions"]:
        if tid in data["technosphere"]:
            raise BuildError(f"{path}: cutoff_exclusions.{tid} is also a technosphere entry: a flow is linked or excluded, not both")
    for prefix, technosphere, proxies in (
        ("", data["technosphere"], data["proxies"]),
        ("substitution.", {**data["technosphere"], **substitution["technosphere"]}, {**data["proxies"], **substitution["proxies"]}),
    ):
        for tid, entry in technosphere.items():
            if "proxy" in entry and entry["proxy"] not in proxies:
                raise BuildError(f"{path}: {prefix}technosphere.{tid}: unknown proxy {entry['proxy']!r}")
        for pid, proxy in proxies.items():
            for item in proxy["inputs"]:
                if "use" not in item:
                    continue  # a library product (ADR 0039): checked against the build's datasets
                target = data["technosphere"].get(item["use"])
                if target is None or "activity" not in target:
                    raise BuildError(f"{path}: {prefix}proxies.{pid}: input {item['use']!r} is not a technosphere entry with an activity")
            problem = _proxy_basis_problem(proxy, data["technosphere"]) or proxy_allocation(proxy)[1]
            if problem:
                raise BuildError(f"{path}: {prefix}proxies.{pid}: {problem}")
    for tid, entry in data["technosphere"].items():
        problem = _levels_problem(tid, entry, data["technosphere"])
        if problem:
            raise BuildError(f"{path}: technosphere.{tid}: {problem}")
    for key, entry in data["allocation"].items():
        if entry["method"] not in RULE_METHODS[entry["rule"]]:
            raise BuildError(f"{path}: allocation.{key}: rule {entry['rule']!r} does not allow method {entry['method']!r}")
    return data


def _levels_problem(tid: str, entry: dict, technosphere: dict) -> str | None:
    """What is wrong with the colder ``levels`` of a cold treatment entry (ADR 0049), or None:
    the entry and each level are treatments with a cold carrier at a temperature, every level is
    colder than the entry and than the level before it (warmest first), and a level has no levels
    of its own."""
    levels = entry.get("levels")
    if not levels:
        return None
    carrier = entry.get("carrier") or {}
    if not entry.get("treatment") or carrier.get("kind") != "cold" or carrier.get("temperature") is None:
        return "levels belong to a treatment entry with a cold carrier at a temperature"
    warmer = carrier["temperature"]
    for level in levels:
        other = technosphere.get(level)
        if other is None:
            return f"level {level!r} is not a technosphere entry"
        supply = other.get("carrier") or {}
        if not other.get("treatment") or supply.get("kind") != "cold" or supply.get("temperature") is None:
            return f"level {level!r} is not a treatment entry with a cold carrier at a temperature"
        if other.get("levels"):
            return f"level {level!r} has levels of its own"
        if supply["temperature"] >= warmer:
            return f"level {level!r} at {supply['temperature']:g} degC is not colder than the level before it ({warmer:g} degC): list them warmest first"
        warmer = supply["temperature"]
    return None


def _input_label(item: dict) -> str:
    """A proxy input as its mappings name it: the technosphere id, or ``<path>#<product>``."""
    if "use" in item:
        return item["use"]
    return f"{item['dataset']['path']}#{item['dataset']['product']}"


def _proxy_mass(proxy: dict) -> float:
    """The inputs' mass on the proxy's basis per unit of it: each amount times the fraction of
    its ``content`` (1 without)."""
    return sum(item["amount"] * (item.get("content") or {}).get("fraction", 1.0) for item in proxy["inputs"])


def _proxy_basis_problem(proxy: dict, technosphere: dict) -> str | None:
    """What is wrong with an estimate proxy's basis (ADR 0039), checked without the datasets: a
    mass or stoichiometric basis needs a proxy in kg and background inputs in kg, and its inputs
    must make up 1 kg on the basis. A library product's unit is checked when the build links it."""
    basis = proxy.get("basis")
    coproducts = proxy.get("coproducts") or []
    if coproducts and basis not in ("mass", "stoichiometric"):
        return f"co-products (ADR 0050) are allocated by their mass or price per kg: the proxy needs a mass or stoichiometric basis, not {basis}"
    if basis is None or basis == "non-mass":
        return None
    if proxy["unit"] != "kilogram":
        return f"a {basis} basis counts mass: the proxy must be in kilogram, not {proxy['unit']} (or declare basis non-mass with its basis_reason)"
    for item in proxy["inputs"]:
        if "use" in item and technosphere[item["use"]]["activity"]["unit"] != "kilogram":
            return f"input {item['use']!r} is in {technosphere[item['use']]['activity']['unit']}, not kilogram: a {basis} basis counts mass"
    total = _proxy_mass(proxy)
    # ADR 0050: with co-products the inputs are the whole route's, so they make up the proxy's kg and the co-products'
    outputs = 1.0 + sum(c["amount"] for c in coproducts)
    if abs(total - outputs) > PROXY_MASS_TOLERANCE:
        terms = " + ".join(f"{_input_label(i)} {i['amount']:g}" + (f" x {i['content']['fraction']:g}" if i.get("content") else "") for i in proxy["inputs"])
        target = f"1 + co-products {outputs - 1.0:.6g} = {outputs:.6g}" if coproducts else "1"
        return f"mass not conserved on its {basis} basis: {terms} = {total:.6g} kg per kg, not {target} (within {PROXY_MASS_TOLERANCE:g})"
    return None


def proxy_allocation(proxy: dict) -> tuple[dict | None, str | None]:
    """How an estimate proxy with co-products (ADR 0050) shares its route's inputs: ``(allocation,
    problem)``. The allocation holds the method, the proxy's ``share`` of every input, the outputs
    (kg per kg of the proxy's substance) and the hierarchy's text; ``None`` without co-products.
    The method follows docs/system-model.md section 2, step 3, as ``allocation_for`` applies it to
    datasets: economic when every output above ``MINOR_COPRODUCT`` of the output mass has a price
    and the price ratio is above ``PRICE_RATIO``, else mass; without the prices, mass. Another
    method is a problem unless the proxy states its ``deviation``."""
    coproducts = proxy.get("coproducts") or []
    if not coproducts:
        return None, None
    main, given = proxy["chemical"], proxy["allocation"]
    outputs: dict[str, float] = {main: 1.0}
    for item in coproducts:
        if item["chemical"] in outputs:
            return None, f"co-product {item['chemical']!r} is named twice, or is the proxy's own chemical"
        outputs[item["chemical"]] = item["amount"]
    total = sum(outputs.values())
    prices = {slug: entry["value"] for slug, entry in (given.get("prices") or {}).items()}
    strange = sorted(set(prices) - set(outputs))
    if strange:
        return None, f"allocation.prices names {', '.join(strange)}, which is not one of its products ({', '.join(outputs)})"
    major = [slug for slug, mass in outputs.items() if mass / total >= MINOR_COPRODUCT]
    ratio: float | None = None
    if len(major) > 1 and all(slug in prices for slug in major):
        values = [prices[slug] for slug in major]
        ratio = math.inf if min(values) == 0 else max(values) / min(values)
    expected = "mass" if ratio is None else ("economic" if ratio > PRICE_RATIO else "mass")
    ratio_text = "unknown (not every product above 1 % of the output mass has a price)" if ratio is None else ("unbounded (a price of 0)" if ratio == math.inf else f"{ratio:.3g}")
    rule = f"price ratio {ratio_text}: economic above {PRICE_RATIO:g}, else mass (WBCSD 2014, docs/system-model.md section 2)"
    method = given["method"]
    if method != expected and not given.get("deviation"):
        return None, f"allocation.method {method} is not the hierarchy's {expected} ({rule}); state allocation.deviation to keep it"
    if method == "economic":
        missing = [slug for slug in major if slug not in prices]
        if missing:
            return None, f"economic allocation needs a price for {', '.join(missing)} (allocation.prices)"
        weights = {slug: mass * prices.get(slug, 0.0) for slug, mass in outputs.items()}  # a minor output without a price weighs 0
    else:
        weights = dict(outputs)
    if weights[main] <= 0:
        return None, f"{main} gets no share of the route under {method} allocation"
    shares = {slug: weight / sum(weights.values()) for slug, weight in weights.items()}
    others = ", ".join(f"{slug} {outputs[slug]:g} kg ({shares[slug]:.4g})" for slug in outputs if slug != main)
    text = (
        f"allocated by {method} ({rule}{'; deviation: ' + given['deviation'] if method != expected else ''}): "
        f"{shares[main]:.4g} of the route's inputs to {main}; its co-products per kg: {others}"
    )
    return {"method": method, "share": shares[main], "shares": shares, "outputs": outputs, "ratio": ratio, "follows_hierarchy": method == expected, "text": text}, None


def merge_process_mappings(library: Path, mappings: dict, report: Report) -> None:
    """Add each ``processes/<id>/lca/mappings.yaml`` (schema
    ``schemas/lci-process-mappings.schema.json``) to *mappings* ``exchanges`` as
    ``"<id>/<key>"``. A file failing its schema, or an exchange that ``lci/mappings.yaml``
    overrides too, is an error with the file."""
    for path in sorted((library / "processes").glob(f"*/{PROCESS_MAPPINGS}")):
        pid, where = path.parents[1].name, str(path.relative_to(library))
        try:
            data = _yaml(path) or {}
        except yaml.YAMLError as failure:
            report.error(where, f"not YAML: {failure}")
            continue
        problems = _schema_problems(data, "lci-process-mappings.schema.json")
        for message in problems:
            report.error(where, message)
        if problems:
            continue
        for key, entry in data["exchanges"].items():
            if f"{pid}/{key}" in mappings["exchanges"]:
                report.error(where, f"exchanges.{key} is also overridden in lci/mappings.yaml (exchanges.{pid}/{key}): keep one, in this file")
                continue
            mappings["exchanges"][f"{pid}/{key}"] = entry


def _texts(value: Any) -> list[str]:
    """Every string in *value*, a parsed YAML node."""
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [t for v in value.values() for t in _texts(v)]
    if isinstance(value, list):
        return [t for v in value for t in _texts(v)]
    return []


def _follows_site(entry: dict) -> bool:
    """Whether the entry's open target follows the install site: the entry is at ``location:
    site``, or its ``open:`` says ``site: true`` (ADR 0058: the licensed activity is fixed, as the
    European steam market, while the open one is per country)."""
    return entry["activity"]["location"] == "site" or bool((entry.get("open") or {}).get("site"))


def _entry_unit(entry: dict, proxies: dict) -> str:
    """The unit a technosphere entry counts in: its activity's, or its proxy's."""
    return entry["activity"]["unit"] if "activity" in entry else proxies[entry["proxy"]]["unit"]


def load_open_background(directory: Path, mappings: dict) -> tuple[dict[str, list[dict]], set[str], list[str]]:
    """The open background activities of ``<directory>/*.yaml`` (ADR 0052, schema
    ``schemas/lci-open-background.schema.json``) by id, the ids an entry with ``location: site``
    follows (exported per location as ``open:<id>:<location>``), and the problems: a file failing
    its schema (a licence off the allow-list among them), an id and location twice, a text naming
    a licensed database (``LICENSED_SOURCES``), an input ``use`` that is no technosphere entry,
    versions of one id with another name, reference product or unit, two activities the installer
    cannot tell apart, and every ``open:`` target of the mappings that names an unknown activity or
    proxy, has another unit than its entry, names one id from a site entry and a fixed one, a fixed
    entry naming an id with several locations, a site entry without a ``fallback`` among the id's
    locations, or a site entry with a target of one location (an Atlas activity, a dataset, a
    proxy). Read in every build (a typo fails the default build too); exported in the open variant
    only. ``check_open_targets`` checks the ``atlas:`` and ``dataset:`` targets against the library."""
    found: dict[str, list[dict]] = {}
    problems: list[str] = []
    for path in sorted(directory.glob("*.yaml")) if directory.is_dir() else []:
        where = f"{directory.name}/{path.name}"
        try:
            data = _yaml(path) or {}
        except yaml.YAMLError as failure:
            problems.append(f"{where}: not YAML: {failure}")
            continue
        errors = _schema_problems(data, "lci-open-background.schema.json")
        problems += [f"{where}: {e}" for e in errors]
        if errors:
            continue
        for activity in data["activities"]:
            label = f"{where}: {activity['id']} ({activity['location']})"
            if any(a["location"] == activity["location"] for a in found.get(activity["id"], [])):
                problems.append(f"{label}: this id and location are defined twice")
                continue
            if activity["location"] == "site":
                problems.append(f"{label}: an open activity has a location; `site` is the entry's, and the activity is defined per location")
            for text in sorted({m.group(0).lower() for t in _texts(activity) for m in [LICENSED_SOURCES.search(t)] if m}):
                problems.append(f"{label}: names {text!r}: an open activity takes no name, value or result of a licensed database, and says so without naming one (ADR 0052)")
            for item in activity.get("inputs") or []:
                if "use" in item and item["use"] not in mappings["technosphere"]:
                    problems.append(f"{label}: input {item['use']!r} is not a technosphere entry of lci/mappings.yaml")
            io = activity.get("input_output")
            if io and not any(io["model"] == m or io["model"].startswith(f"{m} ") for m in IO_MODELS):
                problems.append(f"{label}: input-output model {io['model']!r} is not one ADR 0062 accepts ({', '.join(f'{m}: {why}' for m, why in IO_MODELS.items())}); a model is added by a decision, with its licence")
            activity["_file"] = where
            found.setdefault(activity["id"], []).append(activity)
    identities: dict[tuple, str] = {}
    for oid, versions in sorted(found.items()):
        names = {(v["name"], v["reference_product"], v["unit"]) for v in versions}
        if len(names) > 1:
            # the installer moves a site exchange to another version by location and code only
            problems.append(f"{versions[0]['_file']}: the versions of {oid} differ in name, reference product or unit ({'; '.join(' | '.join(n) for n in sorted(names))}): one id is one activity per location")
        for version in versions:
            identity = (version["name"], version["reference_product"], version["location"], version["unit"])
            if identity in identities:
                problems.append(f"{version['_file']}: {oid} ({version['location']}) has the name, reference product, location and unit of {identities[identity]}: the installer cannot tell them apart")
            identities.setdefault(identity, f"{oid} ({version['location']})")
    site_ids: set[str] = set()
    fixed_ids: set[str] = set()
    for tid, entry in sorted(mappings["technosphere"].items()):
        target = entry.get("open")
        if not target:
            continue
        where = f"lci/mappings.yaml technosphere.{tid}.open"
        unit = entry["activity"]["unit"]
        named = LICENSED_SOURCES.search(target["source"])
        if named:
            problems.append(f"{where}: names {named.group(0)!r}: an open target's source names no licensed database (ADR 0052)")
        site = _follows_site(entry)
        if "proxy" in target:
            proxy = mappings["proxies"].get(target["proxy"])
            if proxy is None:
                problems.append(f"{where}: unknown proxy {target['proxy']!r}")
            elif proxy["unit"] != unit:
                problems.append(f"{where}: proxy {target['proxy']!r} is in {proxy['unit']}, the entry in {unit}")
        if site and "activity" not in target:
            problems.append(f"{where}: the entry follows the site, but an Atlas activity, a dataset, a proxy or an input-output estimate has one location: name an open activity (`activity:`, one version per location, and a `fallback`)")
        if target.get("site") and entry["activity"]["location"] != "site" and "activity" not in target:
            problems.append(f"{where}: `site: true` needs an open `activity:`")
        oid = target.get("activity") or target.get("io")
        if oid is None:
            continue
        versions = found.get(oid)
        if not versions:
            problems.append(f"{where}: no open background activity {oid!r} (lci/open/*.yaml)")
            continue
        estimate = any(v.get("input_output") for v in versions)
        if "io" in target and not estimate:
            problems.append(f"{where}: io: {oid} has no input_output block: a process-based open activity is named with `activity:` (ADR 0062)")
        elif "activity" in target and estimate:
            problems.append(f"{where}: {oid} is an input-output estimate: name it with `io:`, so that the mappings show the low-resolution link (ADR 0062)")
        for version in versions:
            if version["unit"] != unit:
                problems.append(f"{where}: {oid} ({version['location']}) is in {version['unit']}, the entry in {unit}")
        locations = sorted(v["location"] for v in versions)
        if "io" in target:
            fixed_ids.add(oid)
            if len(versions) > 1:
                problems.append(f"{where}: {oid} has several locations ({', '.join(locations)}): an input-output estimate is one region of its model")
            continue
        if site:
            site_ids.add(target["activity"])
            if not target.get("fallback"):
                problems.append(f"{where}: the entry follows the site: name the `fallback` location of {target['activity']} ({', '.join(locations)})")
            elif target["fallback"] not in locations:
                problems.append(f"{where}: fallback {target['fallback']!r} is not a location of {target['activity']} ({', '.join(locations)})")
        else:
            fixed_ids.add(target["activity"])
            if target.get("fallback"):
                problems.append(f"{where}: a fallback belongs to an entry with location: site")
            if len(versions) > 1:
                problems.append(f"{where}: {target['activity']} has several locations ({', '.join(locations)}), but the entry does not follow the site")
    for oid in sorted(site_ids & fixed_ids):
        problems.append(f"lci/mappings.yaml: open activity {oid!r} is named by an entry that follows the site and by a fixed one: give each its own activity")
    for oid, versions in sorted(found.items()):
        if len(versions) > 1 and oid not in site_ids:
            problems.append(f"{versions[0]['_file']}: {oid} has several locations, but no technosphere entry with location: site names it")
    return found, site_ids, problems


def profile(mappings: dict, model: str) -> dict:
    """The mappings a build of *model* links with: the cut-off ones, plus ``substitution:`` for
    the substitution variant."""
    if model == "cutoff":
        return mappings
    extra = mappings["substitution"]
    return {
        **mappings,
        "technosphere": {**mappings["technosphere"], **extra["technosphere"]},
        "proxies": {**mappings["proxies"], **extra["proxies"]},
    }


def validate_dataset(data: Any, where: str) -> dict:
    """Check the fields of core's lci_dataset this builder relies on; raise BuildError."""
    problems: list[str] = []
    if not isinstance(data, dict):
        raise BuildError(f"{where}: not a mapping")
    if data.get("kind") != "lci_dataset":
        problems.append(f"kind is {data.get('kind')!r}, not 'lci_dataset'")
    if data.get("schema") not in DATASET_SCHEMAS:
        problems.append(f"schema {data.get('schema')!r} is not one of {', '.join(DATASET_SCHEMAS)}")
    if not isinstance(data.get("id"), str) or not re.fullmatch(r"[A-Za-z0-9_.\-]+", data.get("id") or ""):
        problems.append("id: missing or not [A-Za-z0-9_.-]+")
    if data.get("scope", "foreground") != "foreground":
        problems.append(f"scope {data.get('scope')!r}: only foreground datasets are exported (a linked dataset is already a footprint)")
    exchanges = data.get("exchanges")
    if not isinstance(exchanges, list) or not exchanges:
        problems.append("exchanges: missing or empty")
        exchanges = []
    keys: list[str] = []
    for number, exchange in enumerate(exchanges):
        at = f"exchanges[{number}]"
        if not isinstance(exchange, dict):
            problems.append(f"{at}: not a mapping")
            continue
        key = exchange.get("key")
        if not isinstance(key, str) or not KEY.match(key):
            problems.append(f"{at}: key {key!r} is not <kind>:<id>")
            continue
        at = key
        keys.append(key)
        if exchange.get("type") not in EXCHANGE_TYPES:
            problems.append(f"{at}: type {exchange.get('type')!r} is not one of {', '.join(EXCHANGE_TYPES)}")
        amount = exchange.get("amount")
        if isinstance(amount, bool) or not isinstance(amount, (int, float)) or not math.isfinite(amount):
            problems.append(f"{at}: amount {amount!r} is not a finite number")
        unit = exchange.get("unit")
        if unit in UNSUPPORTED_UNITS:
            problems.append(f"{at}: unit {unit}: {UNSUPPORTED_UNITS[unit]}")
        elif unit not in UNIT_SCALING:
            problems.append(f"{at}: unit {unit!r} is not one of {', '.join([*UNIT_SCALING, *UNSUPPORTED_UNITS])}")
        problems.extend(f"{at}: {text}" for text in _quality_problems(exchange))
        link = exchange.get("link")
        if link is not None and not isinstance(link, dict):
            problems.append(f"{at}: link is not a mapping")
        if exchange.get("free") and link:
            problems.append(f"{at}: free takes no link")
        if exchange.get("type") == "product":
            if link or exchange.get("free"):
                problems.append(f"{at}: a product has no background")
            if isinstance(amount, (int, float)) and amount < 0:
                problems.append(f"{at}: a product's amount is negative")
    doubled = sorted({k for k in keys if keys.count(k) > 1})
    if doubled:
        problems.append(f"exchanges appear twice: {', '.join(doubled)}")
    if exchanges and not any(isinstance(e, dict) and e.get("type") == "product" for e in exchanges):
        problems.append("a dataset needs at least one product")
    allocation = data.get("allocation")
    if allocation is not None and not isinstance(allocation, dict):
        problems.append("allocation is not a mapping")
    superseded = data.get("superseded_by")
    if superseded is not None:
        if not (isinstance(superseded, dict) and isinstance(superseded.get("id"), str) and isinstance(superseded.get("version"), str)):
            problems.append("superseded_by needs an id and a version")
        elif superseded["id"] == data.get("id") and superseded["version"] == str(data.get("version")):
            problems.append("superseded_by names the dataset itself")
    if problems:
        raise BuildError(f"{where}: " + "; ".join(problems))
    return data


def _flow_identities(exchange: dict) -> list[dict]:
    """The exchange's ``flow:`` (one mapping is read as a list, as in core)."""
    flow = exchange.get("flow")
    return [flow] if isinstance(flow, dict) else [f for f in flow or [] if isinstance(f, dict)]


def _quality_problems(exchange: dict) -> list[str]:
    """What is wrong with the v2 fields of one exchange this builder reads: pedigree, basic
    uncertainty, flow identities."""
    problems = []
    pedigree = exchange.get("pedigree")
    if pedigree is not None:
        scores = pedigree.get("scores") if isinstance(pedigree, dict) else None
        if not (isinstance(scores, list) and len(scores) == 5 and all(isinstance(x, int) and not isinstance(x, bool) and 1 <= x <= 5 for x in scores)):
            problems.append("pedigree.scores is not five integers from 1 to 5")
    basic = exchange.get("basic_uncertainty")
    if pedigree is not None and basic is None:
        # core's table of basic uncertainties by exchange type (quality.BASIC) is not copied here, and
        # core fills the field in every dataset it generates: a hand-written pedigree must state it
        problems.append("pedigree without basic_uncertainty: state it (core's quality.basic_uncertainty for the exchange type)")
    own = exchange.get("uncertainty")
    if isinstance(own, dict) and own.get("pedigree") and not own.get("gsd2") and not own.get("basic"):
        problems.append("uncertainty.pedigree without gsd2 or basic: state the basic uncertainty")
    if basic is not None and (isinstance(basic, bool) or not isinstance(basic, (int, float)) or basic < 1):
        problems.append("basic_uncertainty is not a number of at least 1")
    for number, flow in enumerate(_flow_identities(exchange)):
        uuid = flow.get("uuid")
        if uuid is not None and not (isinstance(uuid, str) and UUID.match(uuid)):
            problems.append(f"flow[{number}].uuid {uuid!r} is not a lower-case UUID")
        if flow.get("list") != "biosphere3":
            continue
        per_unit = flow.get("per_unit", 1.0)
        if isinstance(per_unit, bool) or not isinstance(per_unit, (int, float)) or per_unit <= 0:
            problems.append(f"flow[{number}].per_unit {per_unit!r} is not a positive number")
        if flow.get("unit") and flow["unit"] not in UNIT_SCALING:
            problems.append(f"flow[{number}].unit {flow['unit']!r} has no Brightway unit")
    return problems


def normalise_units(data: dict) -> dict:
    """*data* with every exchange in the unit the export counts its quantity in (g and t in kg,
    MWh in kWh, GJ in MJ, L in m3, ...): Brightway activities count in one unit per kind, and
    the allocation by mass needs kg. The input is not changed."""
    exchanges = []
    for exchange in data["exchanges"]:
        unit, factor = UNIT_SCALING[exchange["unit"]]
        if unit != exchange["unit"] or factor != 1.0:
            exchange = {**exchange, "amount": exchange["amount"] * factor, "unit": unit}
        exchanges.append(exchange)
    return {**data, "exchanges": exchanges}


def _name(exchange: dict) -> str:
    return exchange["key"].split(":", 1)[1]


#: ADR 0053: the provenances of an amount of exactly 0 that make it a declared zero (a flowsheet's
#: result or a stated datum), not a placeholder
DECLARED_ZERO_PROVENANCE = ("calculated", "given")
#: ADR 0053: a zero whose dataset says the release exists but is not quantified (``link.missing``:
#: "the CO that escapes is not estimated", "polymer dust ... not modelled") is a missing number, not a
#: known zero: it stays a gap
UNESTIMATED = re.compile(r"\bnot (?:estimated|modell?ed)\b", re.IGNORECASE)


def _unestimated(exchange: dict) -> bool:
    return bool(UNESTIMATED.search(str((exchange.get("link") or {}).get("missing") or "")))


#: A receiving compartment as core's ``Elementary`` states it, by the first biosphere3 category
#: of its flows (ADR 0053).
COMPARTMENT_CATEGORY = {"air": "air", "water": "water", "soil": "soil", "resource": "natural resource"}
#: ADR 0055: a receiving sub-compartment as core's ``Elementary`` states it, by its biosphere3
#: second category (as core's ``elementary.BIOSPHERE3_CATEGORIES``); ``unspecified`` has none
SUBCOMPARTMENT_CATEGORY = {
    ("air", "urban-close-to-ground"): "urban air close to ground",
    ("air", "non-urban-high-stack"): "non-urban air or from high stacks",
    ("air", "lower-stratosphere"): "lower stratosphere + upper troposphere",
    ("water", "fresh-surface"): "surface water",
    ("water", "ground"): "ground-",
    ("water", "sea"): "ocean",
    ("soil", "agricultural"): "agricultural",
    ("soil", "industrial"): "industrial",
}
#: ADR 0055: how far the factors of a size split (``basis: size``) may sum from 1 kg per kg
SPLIT_TOLERANCE = 1e-6
#: ADR 0055: what a ``biosphere:`` entry that scales or splits an exchange says it counts
ENTRY_BASIS = {
    "size": "particle size split",
    "reaction": "as the products it forms in air",
    "element": "by the mass of the element or ion",
    "volume": "as the volume of liquid water (1 kg = 0.001 m3), the unit of biosphere3's Water",
}


def _entry_flows(entry: dict) -> list[tuple[dict, float, dict]]:
    """The flows of a ``biosphere:`` entry with their factor (kg of the flow per kg of the
    exchange) and sub-compartment variants: ``flow`` first (``factor``, default 1), then each
    item of ``with`` (ADR 0055)."""
    first = (entry["flow"], float(entry.get("factor", 1.0)), dict(entry.get("subcompartments") or {}))
    return [first] + [(item["flow"], float(item["factor"]), dict(item.get("subcompartments") or {})) for item in entry.get("with") or []]


def _biosphere_entry_problem(entry: dict) -> str | None:
    """What is wrong with a ``biosphere:`` entry's flows (ADR 0055), or None: every flow is to the
    same compartment; an entry that scales (``factor``) or splits (``with``) states its ``basis``;
    a size split sums to 1 kg per kg; an element basis names one flow at a factor below 1; a
    flow with sub-compartment variants is the compartment's unspecified flow, and each variant is a
    sub-compartment of that compartment."""
    flows = _entry_flows(entry)
    compartments = {flow["categories"][0] for flow, _, _ in flows}
    if len(compartments) > 1:
        return f"its flows are to {', '.join(sorted(compartments))}: an entry is to one compartment"
    basis = entry.get("basis")
    scales = len(flows) > 1 or flows[0][1] != 1.0
    if scales and basis is None:
        return "it scales or splits the exchange (factor, with) without a basis (size, reaction, element)"
    if basis is not None and not scales:
        return f"basis {basis} on one flow at factor 1: the entry neither scales nor splits"
    if basis == "size" and abs(sum(f for _, f, _ in flows) - 1.0) > SPLIT_TOLERANCE:
        return f"a size split whose factors sum to {sum(f for _, f, _ in flows):.6g}, not 1"
    if basis == "volume" and len(flows) > 1:
        return "basis volume counts a mass as a volume of one flow (water vapour in m3): one flow"
    if basis == "element" and (len(flows) > 1 or flows[0][1] >= 1.0):
        return "basis element counts one element or ion of the species: one flow, at a factor below 1"
    category = next(iter(compartments))
    compartment = next((c for c, cat in COMPARTMENT_CATEGORY.items() if cat == category), None)
    for flow, _, subcompartments in flows:
        if subcompartments and len(flow["categories"]) != 1:
            return f"{flow['name']} ({'::'.join(flow['categories'])}) has sub-compartment variants but is not the unspecified flow"
        wrong = sorted(s for s in subcompartments if (compartment, s) not in SUBCOMPARTMENT_CATEGORY)
        if wrong:
            return f"{flow['name']}: {', '.join(wrong)} is not a sub-compartment of {compartment}"
    return None


def _stated_compartment(exchange: dict) -> str | None:
    """The receiving compartment the dataset states for an emission or a resource: its
    ``link.elementary.compartment``, air when ``link.elementary`` gives none (core's default), and
    None without ``link.elementary``: core then states no compartment (a drain is water, a vent is
    air) and the build does not guess one either (ADR 0053)."""
    spec = (exchange.get("link") or {}).get("elementary")
    if spec is None:
        return None
    return spec.get("compartment") or "air"


def _cas(value: Any) -> str | None:
    """A CAS number without leading zeros (``000079-10-7`` is ``79-10-7``), or None."""
    if not value:
        return None
    text = str(value).strip()
    return text.lstrip("0") or None


def _cas_valid(cas: str) -> bool:
    """The CAS check digit: the digits before it, from the right, weighted 1, 2, 3, ..."""
    digits = cas.replace("-", "")
    body, check = digits[:-1], int(digits[-1])
    return sum(int(d) * i for i, d in enumerate(reversed(body), 1)) % 10 == check


def _biosphere_key(key: str) -> tuple[str | None, str | None, str | None]:
    """A ``biosphere:`` entry id's compartment and CAS number (``<compartment>:<CAS>``, else
    None, None) and origin (``/<origin>``, else None)."""
    head, _, origin = key.partition("/")
    compartment, colon, cas = head.partition(":")
    return (compartment, cas, origin or None) if colon else (None, None, origin or None)


def _properties(exchange: dict, allocation: dict) -> dict:
    """A product's properties: the study's (allocation.properties, prices) over the dataset's."""
    own = dict(exchange.get("properties") or {})
    given = dict((allocation.get("properties") or {}).get(_name(exchange)) or {})
    if given.get("price") is None and _name(exchange) in (allocation.get("prices") or {}):
        given["price"] = allocation["prices"][_name(exchange)]
    return {k: given.get(k) if given.get(k) is not None else own.get(k) for k in ("price", "energy", "exergy")}


def shares(dataset: dict, allocation: dict, where: str) -> dict[str, float]:
    """Each product's share of the burdens (by key) under ``allocation['method']``, as core's
    ``allocation.weights``; raise BuildError when the method cannot apply."""
    products = [e for e in dataset["exchanges"] if e["type"] == "product"]
    method = allocation.get("method", "mass")
    if len(products) == 1:
        return {products[0]["key"]: 1.0}
    if method not in PROPORTIONAL:
        raise BuildError(
            f"{where}: allocation {method!r} cannot be exported as one activity per co-product; "
            f"use one of {', '.join(PROPORTIONAL)}"
        )
    raw: dict[str, float] = {}
    minor = minor_coproducts(dataset)
    for product in products:
        name = _name(product)
        if method == "shares":
            value = (allocation.get("shares") or {}).get(name)
            if value is None:
                raise BuildError(f"{where}: allocation shares: no share of {name}")
            raw[product["key"]] = float(value)
        elif method == "mass":
            if product["unit"] != "kg":
                raise BuildError(f"{where}: mass allocation: {name} is counted in {product['unit']}, not kg")
            raw[product["key"]] = float(product["amount"])
        else:
            what = {"economic": "price", "energy": "energy", "exergy": "exergy"}[method]
            value = _properties(product, allocation)[what]
            if value is None and method == "economic" and product["key"] in minor:
                value = 0.0  # a co-product below 1 % of the output mass without a price has no economic weight
            if value is None and method == "economic":
                raise BuildError(
                    f"{where}: economic allocation: no price of {name} in the study or the dataset, and the export "
                    "takes no registry price (none is recorded yet; docs/registry.md, Missing prices)"
                )
            if value is None:
                raise BuildError(f"{where}: {method} allocation: no {what} of {name}")
            raw[product["key"]] = float(product["amount"]) * float(value)
    total = sum(raw.values())
    if total <= 0:
        raise BuildError(f"{where}: {method} allocation gives the products no weight")
    return {k: v / total for k, v in raw.items()}


def minor_coproducts(dataset: dict) -> set[str]:
    """Keys of the co-products below 1 % of the output mass (only when every product is in kg)."""
    products = [e for e in dataset["exchanges"] if e["type"] == "product"]
    if len(products) < 2 or any(p["unit"] != "kg" for p in products):
        return set()
    mass = sum(float(p["amount"]) for p in products)
    return {p["key"] for p in products if mass > 0 and float(p["amount"]) / mass < MINOR_COPRODUCT}


def price_ratio(dataset: dict, allocation: dict) -> float | None:
    """The WBCSD decision ratio: the highest over the lowest price per kg of the co-products,
    leaving out co-products below 1 % of the output mass. None when a considered co-product has
    no price, or when a co-product is not counted in kg (prices per MJ and per kg do not compare,
    and the rule's alternative, mass allocation, needs kg). 1 when only one co-product is left:
    there is nothing to compare, so the rule gives mass."""
    products = [e for e in dataset["exchanges"] if e["type"] == "product"]
    if len(products) < 2 or any(p["unit"] != "kg" for p in products):
        return None
    minor = minor_coproducts(dataset)
    considered = [p for p in products if p["key"] not in minor]
    if len(considered) == 1:
        return 1.0
    prices = [_properties(p, allocation)["price"] for p in considered]
    if any(price is None for price in prices):
        return None
    low, high = min(map(float, prices)), max(map(float, prices))
    if high <= 0:
        return None
    return math.inf if low <= 0 else high / low


@dataclass
class Allocation:
    """The method the export uses for one dataset, and why (docs/system-model.md)."""

    allocation: dict
    source: str  # mappings | study | dataset | default | hierarchy
    rule: str  # single-output, a RULE_METHODS key, or unresolved
    reason: str
    finding: str | None = None


def choose_allocation(pid: str, data: dict, study_allocation: dict | None, mappings: dict) -> Allocation:
    """Apply the multi-functionality hierarchy: a curated rule (mappings ``allocation``) first;
    else the study's or dataset's method if it is the WBCSD price-ratio choice; else the
    price-ratio choice; else the given method, with a finding. A deviation from the hierarchy is
    stated where core allows it, ``allocation.deviation`` of the study or of the dataset (the
    study's first), or as a curated rule (``rule: deviation``) in the mappings, which wins."""
    own = data.get("allocation") or {}
    if study_allocation:
        base, source = study_allocation, "study"
    elif own:
        base, source = own, "dataset"
    else:
        base, source = {"method": "mass"}, "default"
    method = base.get("method", "mass")
    products = [e for e in data["exchanges"] if e["type"] == "product"]
    if len(products) == 1:
        return Allocation(base, source, "single-output", "one product: nothing to allocate")

    ratio = price_ratio(data, base)
    expected = None if ratio is None else ("economic" if ratio > PRICE_RATIO else "mass")
    ratio_text = "unbounded (a co-product has price 0)" if ratio == math.inf else f"{ratio:.3g}" if ratio is not None else "unknown"
    wbcsd = f"price ratio {ratio_text}: economic above {PRICE_RATIO:g}, else mass (WBCSD 2014)"
    not_kg = [_name(p) for p in products if p["unit"] != "kg"]
    gap = (
        f"{', '.join(not_kg)} is not counted in kg, so the WBCSD price ratio (per kg) does not apply"
        if not_kg else "not every co-product above 1 % of the output mass has a price, so the WBCSD price ratio is unknown"
    )

    entry = mappings["allocation"].get(f"{pid}/{data['id']}") or mappings["allocation"].get(pid)
    if entry:
        rule = entry["rule"]
        finding = None
        allocation = {**base, "method": entry["method"]}
        if "shares" in entry:
            allocation["shares"] = entry["shares"]
        if rule == "co2-cutoff":
            names = {_name(p) for p in products}
            co2 = entry["product"]
            if co2 not in names:
                raise BuildError(f"lci/mappings.yaml allocation.{pid}: co2-cutoff product {co2!r} is not a product of dataset {data['id']}")
            given = (allocation.get("shares") or {}).get(co2)
            if given is None or float(given) != 0:
                raise BuildError(
                    f"lci/mappings.yaml allocation.{pid}: co2-cutoff gives {co2} a share of {given!r} of the main process; "
                    "the cut is before conditioning, so its share is 0 and its conditioning is a separate dataset"
                )
        if rule in ("economic", "mass") and expected is None:
            finding = f"rule {rule}: {gap}, so it cannot be confirmed"
        elif rule in ("economic", "mass") and expected != rule:
            finding = f"rule {rule}, but the {wbcsd}"
        elif rule == "physical-energy":
            zero = [_name(p) for p in products if _properties(p, base)["energy"] == 0]
            if zero:
                finding = f"energy allocation, but {', '.join(zero)} has no energy content (the hierarchy then goes to step 3)"
        return Allocation(allocation, "mappings", rule, " ".join(entry["reason"].split()), finding)

    if expected == method:
        return Allocation(base, source, expected, wbcsd)
    deviation = " ".join(str(base.get("deviation") or own.get("deviation") or "").split())
    if deviation and method in PROPORTIONAL:
        return Allocation(base, source, "deviation", deviation)
    if expected:
        finding = (
            f"the {source}'s {method} allocation is not the hierarchy's {expected} ({wbcsd}); {expected} is exported. "
            f"State the reason in allocation.deviation of the study or the dataset (or a curated rule in lci/mappings.yaml allocation) to keep {method}"
        )
        return Allocation({**base, "method": expected}, "hierarchy", expected, wbcsd, finding)
    finding = (
        f"{method} allocation ({source}) does not follow the documented hierarchy: no allocation.deviation and no curated rule "
        f"in lci/mappings.yaml allocation, and {gap}"
    )
    return Allocation(base, source, "unresolved", "not shown to follow the hierarchy (see the build's findings)", finding)


@dataclass
class Dataset:
    path: str  # from the library root
    data: dict
    allocation: dict
    allocation_source: str  # mappings | study | dataset | default | hierarchy
    shares: dict[str, float]
    rule: str = "single-output"
    reason: str = ""
    finding: str | None = None
    #: sha256 of the dataset as read, before its units are normalised
    sha256: str = ""
    #: the data quality rating of lca/manifest.json (``data_quality``), for the plant's generated dataset
    data_quality: dict | None = None
    #: the dataset that replaces this one (``superseded_by``), resolved against the build
    successor: dict | None = None


@dataclass
class Process:
    pid: str
    manifest: dict
    study: dict | None
    factors: dict | None
    datasets: list[Dataset]
    chemicals: dict[str, str]  # inventory key -> chemical slug (process.yaml)
    grades: dict[str, str] = field(default_factory=dict)  # inventory key -> grade (registry.flow_grade)
    # design case -> inventory key -> chemical slug / grade, from the process.yaml flows that name
    # a `case` (ADR 0061): a design case's own dataset names its own product
    case_chemicals: dict[str, dict[str, str]] = field(default_factory=dict)
    case_grades: dict[str, dict[str, str]] = field(default_factory=dict)


def _data_quality(path: Path, report: Report, where: str) -> dict | None:
    """The data quality rating core writes into ``lca/manifest.json`` (``data_quality``: TfS DQR
    with TeR, GeR and TiR, the PEF-style P, C and DQR, the primary data share, the weighting
    basis), or None when the manifest has none (written before core recorded it, or no manifest)."""
    if not path.is_file():
        return None
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as failure:
        report.warn(where, f"not valid JSON, its data quality rating is not read: {failure}")
        return None
    rating = manifest.get("data_quality") if isinstance(manifest, dict) else None
    return rating if isinstance(rating, dict) else None


def resolve_successors(processes: list[Process], report: Report) -> None:
    """Resolve every ``superseded_by`` (a dataset id and version) against the datasets of the
    build, the same process first. A deprecated dataset stays in the database: only the pointer is
    added. A successor that is not in the build (unpublished, or a typo) is a warning."""
    for process in processes:
        for dataset in process.datasets:
            target = dataset.data.get("superseded_by")
            if not target:
                continue
            candidates = [(p, d) for p in [process, *[q for q in processes if q is not process]] for d in p.datasets if d.data["id"] == target["id"] and d is not dataset]
            found = next((c for c in candidates if _dataset_version(c[1])[0] == str(target["version"])), next(iter(candidates), None))
            entry: dict[str, Any] = {"id": target["id"], "version": str(target["version"]), "process": None, "resolved": found is not None, "activities": []}
            if found is None:
                report.warn(dataset.path, f"superseded_by {target['id']} {target['version']} is not a dataset of this build: the pointer is kept, but names nothing here")
            else:
                other, successor = found
                have = _dataset_version(successor)[0]
                if have != entry["version"]:
                    report.warn(dataset.path, f"superseded_by {target['id']} {entry['version']}, but the build has version {have}")
                entry["process"] = other.pid
                entry["activities"] = [f"{other.pid}:{successor.data['id']}:{key}" for key in sorted(successor.shares) if successor.shares[key] > 0]
            dataset.successor = entry


def check_system_models(processes: list[Process], model: str, report: Report) -> None:
    """A dataset that states its system model must fit the build: the cut-off build
    takes cut-off datasets; the substitution variant is made from cut-off or substitution ones.
    One database never mixes system models (docs/system-model.md)."""
    allowed = {"cutoff": ("cutoff",), "substitution": ("cutoff", "substitution")}[model]
    for process in processes:
        for dataset in process.datasets:
            stated = dataset.data.get("system_model")
            if stated and stated not in allowed:
                report.error(dataset.path, f"system_model {stated!r} does not fit the {model} build (it takes {', '.join(allowed)})")


def _discover(library: Path, report: Report, mappings: dict, public: bool = False, products: reg.Registry | None = None) -> list[Process]:
    products = products or reg.Registry({})
    processes = []
    for manifest_path in sorted((library / "processes").glob("*/process.yaml")):
        folder = manifest_path.parent
        files = []
        if (folder / "lca" / "dataset.yaml").is_file():
            files.append(folder / "lca" / "dataset.yaml")
        files.extend(sorted((folder / "lca" / "datasets").glob("*.yaml")))
        if not files:
            continue
        manifest = _yaml(manifest_path) or {}
        pid = manifest.get("id")
        if pid != folder.name:
            report.error(str(manifest_path.relative_to(library)), f"id {pid!r} differs from folder name {folder.name!r}")
            continue
        if public and not is_public(manifest):
            continue
        study = _yaml(folder / "lca" / "lca.yaml") if (folder / "lca" / "lca.yaml").is_file() else None
        factors = _yaml(folder / "lca" / "factors.yaml") if (folder / "lca" / "factors.yaml").is_file() else None
        chemicals, grades, case_chemicals, case_grades = {}, {}, {}, {}
        for group in ("inputs", "outputs", "utilities"):
            for item in (manifest.get("chemistry") or {}).get(group, []) or []:
                if item.get("inventory_key"):
                    slug, grade, problem = reg.flow_grade(products, pid, item)
                    if problem:
                        report.error(str(manifest_path.relative_to(library)), f"chemistry.{group}: {problem}")
                    if item.get("case"):
                        case_chemicals.setdefault(item["case"], {})[item["inventory_key"]] = slug
                        if grade:
                            case_grades.setdefault(item["case"], {})[item["inventory_key"]] = grade
                        continue
                    chemicals[item["inventory_key"]] = slug
                    if grade:
                        grades[item["inventory_key"]] = grade
        quality = _data_quality(folder / "lca" / "manifest.json", report, str((folder / "lca" / "manifest.json").relative_to(library)))
        datasets = []
        for path in files:
            where = str(path.relative_to(library))
            try:
                raw = validate_dataset(_yaml(path), where)
                data = normalise_units(raw)
                study_allocation = (study or {}).get("allocation") if path.name == "dataset.yaml" else None
                choice = choose_allocation(pid, data, study_allocation, mappings)
                # core leaves allocation.method out of a dataset when it is its default, mass
                if choice.source == "study" and data.get("allocation") and data["allocation"].get("method", "mass") != study_allocation.get("method", "mass"):
                    report.warn(where, f"study allocation {study_allocation.get('method', 'mass')!r} differs from the dataset's default {data['allocation'].get('method', 'mass')!r}: the study's is used")
                if choice.finding:
                    report.warn(where, f"allocation: {choice.finding}")
                datasets.append(
                    Dataset(where, data, choice.allocation, choice.source, shares(data, choice.allocation, where), choice.rule, choice.reason, choice.finding, _content_sha256(raw),
                        quality if path.name == "dataset.yaml" else None)
                )
            except BuildError as failure:
                report.errors.append(str(failure))
        if datasets:
            processes.append(Process(pid, manifest, study, factors, datasets, chemicals, grades, case_chemicals, case_grades))
    return processes


def check_overrides(library: Path, processes: list[Process], mappings: dict, registry: set[str], report: Report, public: bool, foreign: frozenset[str] = frozenset()) -> None:
    """An override that cannot apply is an error, not a quiet gap (ADR 0026): a key matching no
    exchange, or a ``chemical`` no registry or mappings entry knows. A public build does not load
    the unpublished processes, so it checks only the keys of those it holds. *foreign* are the
    overrides of mappings written for another library (the fallback to the process library's own):
    they need not fit this one."""
    keys = {p.pid: {e["key"] for d in p.datasets for e in d.data["exchanges"]} for p in processes}
    every = set().union(*keys.values()) if keys else set()
    for key, entry in mappings["exchanges"].items():
        if key in foreign:
            continue
        chemical = entry.get("chemical")
        if chemical and chemical not in registry and chemical not in mappings["technosphere"] and chemical not in mappings["cutoff_exclusions"]:
            report.error("lci mappings", f"exchanges.{key}: chemical {chemical!r} is not in the registry or the mappings")
        if entry.get("biosphere") and entry["biosphere"] not in mappings["biosphere"]:
            report.error("lci mappings", f"exchanges.{key}: biosphere {entry['biosphere']!r} is not an entry of lci/mappings.yaml biosphere (ADR 0053)")
        if key in every:
            continue
        pid, slash, exchange = key.partition("/")
        if not slash:
            if not public:
                report.error("lci mappings", f"exchanges.{key}: no dataset has this exchange")
        elif pid in keys:
            if exchange not in keys[pid]:
                report.error("lci mappings", f"exchanges.{key}: {pid}'s datasets have no exchange {exchange!r}")
        elif not (library / "processes" / pid / "process.yaml").is_file():
            report.error("lci mappings", f"exchanges.{key}: no process {pid!r} in this library")


# --- linking ---------------------------------------------------------------------------------


def _chemical(process: Process, exchange: dict, mappings: dict, registry: set[str]) -> str | None:
    override = mappings["exchanges"].get(f"{process.pid}/{exchange['key']}") or mappings["exchanges"].get(exchange["key"]) or {}
    if override.get("chemical"):
        return override["chemical"]
    if exchange["key"] in process.chemicals:
        return process.chemicals[exchange["key"]]
    name = _name(exchange).lower()
    return name if name in registry else None


def _outgoing(exchange: dict) -> bool:
    """An output the plant sends away (a waste, a vent, an export): the direction rule of ADR 0042
    applies. A negative output linked to a supply is an avoided-burden credit, which the cut-off
    build refuses by its sign and the substitution variant takes."""
    return exchange["type"] == "output" and float(exchange["amount"]) >= 0


@dataclass
class Linker:
    mappings: dict
    db_name: str
    registry: set[str]
    #: registry slugs of kind ``utility``: an output of one (heat to cooling water, wastewater to
    #: treatment) is a service another Atlas process may provide, so it may link inside the Atlas
    utilities: set[str] = field(default_factory=set)
    #: chemical slug -> [(process id, activity row)] of every Atlas activity that makes it
    producers: dict[str, list[tuple[str, dict]]] = field(default_factory=dict)
    #: (path, product key) -> activity row, for link.dataset
    by_dataset: dict[tuple[str, str], dict] = field(default_factory=dict)
    proxies_used: set[str] = field(default_factory=set)
    model: str = "cutoff"
    markets: list[mk.Market] = field(default_factory=list)
    #: the region hierarchy every regional fallback walks (lci/regions.yaml, ADR 0059)
    hierarchy: rg.Hierarchy = field(default_factory=rg.default)
    #: market code -> its activity row (exported markets only)
    market_rows: dict[str, dict] = field(default_factory=dict)
    #: plant activity code -> the dataset it is allocated from (for the allocation check)
    datasets: dict[str, Dataset] = field(default_factory=dict)
    #: plant activity code -> its row
    rows: dict[str, dict] = field(default_factory=dict)
    #: estimate proxies (ADR 0039) this build cannot use -> why (a product it names is not in the
    #: build): an exchange mapped to one is a gap, unless a library producer of its chemical is linked
    unavailable: dict[str, str] = field(default_factory=dict)
    #: estimate proxies refused (ADR 0039) -> the error, reported once when an exchange is mapped to
    #: one and no library producer of its chemical takes precedence
    refused: dict[str, str] = field(default_factory=dict)
    #: the refused estimate proxies an exchange was mapped to
    attempted: set[str] = field(default_factory=set)
    #: ADR 0052: ``open`` in the open background variant, else None (the default build)
    background: str | None = None
    #: open background activities by id (``load_open_background``), and the ids that follow the site
    open_activities: dict[str, list[dict]] = field(default_factory=dict)
    open_site: set[str] = field(default_factory=set)
    #: the open activity ids an exported exchange links (each exported with all its locations)
    open_used: set[str] = field(default_factory=set)
    #: technosphere id -> the open activity it links at its fallback: no version at the default site location
    open_fallbacks: dict[str, str] = field(default_factory=dict)
    #: technosphere id -> (problem, entries without an open target) of its chain; None: complete
    _open_chains: dict[str, tuple[str | None, frozenset[str]]] = field(default_factory=dict)

    def known(self, tid: str | None) -> bool:
        return bool(tid) and (tid in self.mappings["technosphere"] or tid in self.mappings["cutoff_exclusions"])

    def takes_output(self, tid: str) -> bool:
        """Whether a plant's output may link to the technosphere id *tid* (ADR 0042): a treatment
        or disposal service (``treatment: true``: wastewater treatment, heat rejected to cooling
        water, landfill), a cut-off exclusion (not exported), or a credit of the substitution
        variant (``substitution.technosphere``). Every other entry is a supply (a market or a
        producer): a positive technosphere exchange is a consumption, so an output linked to it
        would be booked as bought in (#596)."""
        if tid in self.mappings.get("cutoff_exclusions", {}):
            return True
        if self.model != "cutoff" and tid in (self.mappings.get("substitution") or {}).get("technosphere", {}):
            return True
        return bool((self.mappings["technosphere"].get(tid) or {}).get("treatment"))

    def service(self, chemical: str | None) -> bool:
        """Whether an output of *chemical* is a service another Atlas process provides (heat to
        cooling water, wastewater to treatment): a utility of the registry whose technosphere
        entry is a treatment (``treatment: true``). An output of a supplied utility (exported
        steam, electricity, instrument air) is not, and neither is a utility without an entry:
        the flag, not the registry kind, says which utilities take outputs (ADR 0042)."""
        return chemical in self.utilities and chemical in self.mappings["technosphere"] and self.takes_output(chemical)

    def refuse_supply(self, exchange: dict, tid: str, where: str, how: str) -> None:
        """An explicit mapping (an override's ``use``, the dataset's ``link.factor``) that links an
        output to a supply is an error in every build (ADR 0042): it would book the output as bought in."""
        if _outgoing(exchange) and not self.takes_output(tid):
            raise BuildError(
                f"{where}: an output, but {how} {tid!r}, a supply: a technosphere exchange is a consumption, so the output would be "
                "booked as bought in (#596, ADR 0042). An output links only to a treatment entry (treatment: true in lci/mappings.yaml) "
                "or a cut-off exclusion; without one, remove the mapping and it stays a reported gap"
            )

    def level(self, tid: str, exchange: dict) -> str:
        """The entry that serves *exchange* for the technosphere id *tid* (ADR 0049): *tid* itself,
        unless it lists colder ``levels`` and the exchange's carrier is colder than *tid*'s; then
        the warmest of *tid* and its levels whose supply is at or below the exchange's temperature.
        When none serves, the coldest level (whose range check then refuses the exchange)."""
        entry = self.mappings["technosphere"].get(tid) or {}
        if not entry.get("levels") or not exchange.get("carrier"):
            return tid
        serving = [t for t in (tid, *entry["levels"]) if not self.range_refusal(t, exchange)]
        if not serving:
            return entry["levels"][-1]
        return max(serving, key=lambda t: self.mappings["technosphere"][t]["carrier"]["temperature"])

    def range_refusal(self, tid: str, exchange: dict) -> str | None:
        """Why the shared technosphere entry *tid* cannot serve *exchange*: the entry states an
        operating range as a ``carrier`` (the chilled-water proxy, from a chiller at 6 degC) and
        the exchange's own carrier is outside it (``carrier_refusal``, ADR 0048). None when either
        states no carrier."""
        return carrier_refusal(exchange.get("carrier"), (self.mappings["technosphere"].get(tid) or {}).get("carrier"))

    def refuse_range(self, tid: str, exchange: dict, where: str) -> None:
        """An implicit link (the inventory key's chemical, the dataset's ``link.factor``) to a
        shared entry outside its operating range is a reported gap, not a link (ADR 0048): a
        brine at -15 degC is not served by a chiller at 6 degC, and its burden would be
        understated."""
        refusal = self.range_refusal(tid, exchange)
        if refusal:
            raise GapError(
                f"{where}: {tid!r} in lci/mappings.yaml serves a narrower range: {refusal} (ADR 0048); a colder level needs its own "
                "entry, until then this is a gap",
                "technosphere",
            )

    def link(self, tid: str, unit: str, where: str, key: str) -> tuple[str, dict | str]:
        """A technosphere id as ``("technosphere", fields)``, or ``("excluded", decision)`` when
        the cut-off model leaves it out of the producer's system."""
        if tid in self.mappings["technosphere"]:
            return "technosphere", self.technosphere(tid, unit, where)
        excluded = self.mappings["cutoff_exclusions"][tid]
        if self.model != "cutoff":
            raise BuildError(f"{where}: {tid!r} is excluded under cut-off and has no {self.model} mapping (lci/mappings.yaml substitution.technosphere)")
        return "excluded", " ".join(excluded["decision"].split())

    def _proxy_target(self, pid: str) -> dict:
        proxy = self.mappings["proxies"][pid]
        if not proxy.get("basis"):
            self.proxies_used.add(pid)
        # an estimate proxy (ADR 0039) is resolved by the caller (``build_activities``): a library
        # producer of its chemical takes precedence, also over a proxy this build cannot use or
        # refuses; without one the exchange is marked as an estimate, or is a gap
        return {
            "name": proxy["name"],
            "reference product": proxy["reference_product"],
            "unit": proxy["unit"],
            "location": proxy["location"],
            "database": self.db_name,
            "atlas location rule": "fixed",
            **({"_estimate": pid} if proxy.get("basis") else {"atlas proxy": pid}),
        }

    def technosphere(self, tid: str, unit: str, where: str) -> dict:
        entry = self.mappings["technosphere"][tid]
        if self.background == "open":
            # ADR 0052: the entry's open target (or a unit proxy whose chain is open), else an OpenGap
            problem, missing = self.open_chain(tid)
            if problem:
                raise OpenGap(f"{where}: no open target: {problem}", missing)
        if "proxy" in entry:
            target = self._proxy_target(entry["proxy"])
        elif self.background == "open":
            target = self.open_link(tid, entry, where)
        else:
            activity = entry["activity"]
            site = activity["location"] == "site"
            target = {
                "name": activity["name"],
                "reference product": activity["reference_product"],
                "unit": activity["unit"],
                "location": self.mappings["default_site_location"] if site else activity["location"],
                "atlas location rule": "site" if site else "fixed",
            }
        if target["unit"] != unit:
            raise BuildError(f"{where}: mapped to {tid!r} in {target['unit']}, but the exchange is in {unit}")
        return target

    # --- the open background profile (ADR 0052) --------------------------------------------------

    def open_atlas_row(self, spec: str, entry: dict) -> dict | None:
        """The Atlas activity an ``open: {atlas: <chemical>[/<grade>]}`` target links, as
        install(prefer_atlas=True) picks for an input: the market of the chemical and grade at the
        entry's location (``markets.choose``: else GLO, RER), else its first producer (of the
        grade), a current study dataset first. None when the build has none."""
        chemical, _, grade = spec.partition("/")
        location = entry["activity"]["location"]
        market, _ = mk.choose(self.markets, chemical, grade or None, None if location == "site" else location, hierarchy=self.hierarchy)
        row = self.market_rows.get(market.code) if market else None
        if row is not None:
            return row
        plants = self._open_atlas_plants(chemical, grade)
        return plants[0] if plants else None

    def _open_atlas_plants(self, chemical: str, grade: str) -> list[dict]:
        plants = [r for _, r in self.producers.get(chemical, []) if (not grade or r.get("grade") == grade) and not r.get("exported_energy") and not r.get("not_producer")]
        plants.sort(key=lambda r: (r.get("deprecated", False), r.get("design_case") is not None, r["code"]))
        return plants

    def open_atlas_ambiguous(self, spec: str, entry: dict) -> list[str]:
        """The processes an ``open: {atlas: ...}`` target could take when it resolves to a plant
        (no market of the chemical and grade) and more than one current process makes it; empty
        when the choice is unique. The first by code would be taken silently, so a second
        producer added later (e-fuels-1's naphtha) would redirect every consumer: such a target
        is a gap until the curator pins one plant with ``open: {dataset: ...}`` (ADR 0052)."""
        chemical, _, grade = spec.partition("/")
        location = entry["activity"]["location"]
        market, _ = mk.choose(self.markets, chemical, grade or None, None if location == "site" else location)
        if market is not None and self.market_rows.get(market.code) is not None:
            return []
        current = [r for r in self._open_atlas_plants(chemical, grade) if not r.get("deprecated", False) and r.get("design_case") is None]
        processes = sorted({r["code"].split(":", 1)[0] for r in current})
        return processes if len(processes) > 1 else []

    def open_chain(self, tid: str) -> tuple[str | None, frozenset[str]]:
        """Whether the technosphere entry *tid* resolves under the open profile, all the way: its
        ``open:`` target exists in the build, and a proxy's or open activity's inputs resolve in
        turn. ``(None, ())`` when it does, else the problem and the entries without a target. A
        cycle (an open activity reaching itself) is no problem in itself: Brightway solves it; a
        gap anywhere on the cycle is a gap of every entry on it."""
        problem, missing, _ = self._open_chain(tid, {})
        return problem, missing

    def _open_chain(self, tid: str, active: dict[str, int]) -> tuple[str | None, frozenset[str], int]:
        """``open_chain`` with the entries being resolved (*active*, by depth) and the lowest depth
        of an active entry the result read. An active entry reached again is taken as complete
        for now; a result that read one below its own depth is provisional (it lacks that entry's
        own problems) and is not memoised, so a later call resolves it again from its own root."""
        if tid in self._open_chains:
            return (*self._open_chains[tid], len(active))
        if tid in active:
            return None, frozenset(), active[tid]
        depth = active[tid] = len(active)
        try:
            problem, missing, low = self._open_chain_of(tid, active)
        finally:
            del active[tid]
        if low >= depth:
            self._open_chains[tid] = (problem, missing)
        return problem, missing, min(low, depth)

    def _open_chain_of(self, tid: str, active: dict[str, int]) -> tuple[str | None, frozenset[str], int]:
        entry = self.mappings["technosphere"].get(tid)
        nothing = len(active)  # no active entry read
        if entry is None:
            return f"{tid!r} is not a technosphere entry", frozenset([tid]), nothing
        if "proxy" in entry:
            return self._open_inputs(self.mappings["proxies"][entry["proxy"]]["inputs"], f"{tid} -> proxy:{entry['proxy']}", active)
        if not entry.get("open"):
            return f"{tid} ({entry['activity']['name']}) has none", frozenset([tid]), nothing
        target = entry["open"]
        if "atlas" in target and self.open_atlas_row(target["atlas"], entry) is None:
            return f"{tid}: no Atlas activity of {target['atlas']} in this build", frozenset([tid]), nothing
        if "atlas" in target and (several := self.open_atlas_ambiguous(target["atlas"], entry)):
            return (
                f"{tid}: open target atlas: {target['atlas']} has no market and {len(several)} producing processes "
                f"({', '.join(several)}); pin one with open: {{dataset: {{path, product}}}} (ADR 0052)"
            ), frozenset([tid]), nothing
        if "dataset" in target and (target["dataset"]["path"], target["dataset"]["product"]) not in self.by_dataset:
            return f"{tid}: {target['dataset']['path']}#{target['dataset']['product']} is not in this build", frozenset([tid]), nothing
        if "proxy" in target:
            pid = target["proxy"]
            problem = self.refused.get(pid) or self.unavailable.get(pid)
            if problem:
                return f"{tid} -> proxy:{pid}: {problem}", frozenset([tid]), nothing
            return self._open_inputs(self.mappings["proxies"][pid]["inputs"], f"{tid} -> proxy:{pid}", active)
        if "activity" in target:
            inputs = [i for version in self.open_activities[target["activity"]] for i in version.get("inputs") or []]
            return self._open_inputs(inputs, f"{tid} -> open:{target['activity']}", active)
        if "io" in target and (chemical := target.get("chemical")) and self.open_atlas_row(chemical, entry) is not None:
            # ADR 0062: a process dataset always wins; an estimate has no inputs, so nothing else to resolve
            return (
                f"{tid}: io: {target['io']} stands for {chemical}, which an Atlas activity of this build makes: link it with "
                f"open: {{atlas: {chemical}}} or {{dataset: {{path, product}}}}; a process dataset always wins over an input-output estimate (ADR 0062)"
            ), frozenset([tid]), nothing
        return None, frozenset(), nothing

    def _open_inputs(self, inputs: list[dict], via: str, active: dict[str, int]) -> tuple[str | None, frozenset[str], int]:
        problems, missing, low = [], set(), len(active)
        for item in inputs:
            if "use" in item:
                problem, lacking, reached = self._open_chain(item["use"], active)
                low = min(low, reached)
                if problem:
                    problems.append(problem)
                    missing |= lacking
            elif (item["dataset"]["path"], item["dataset"]["product"]) not in self.by_dataset:
                problems.append(f"{_input_label(item)} is not in this build")
        if not problems:
            return None, frozenset(), low
        return f"{via}: {'; '.join(sorted(set(problems)))}", frozenset(missing), low

    def open_link(self, tid: str, entry: dict, where: str) -> dict:
        """The link fields of the entry's ``open:`` target, whose chain ``open_chain`` found
        complete: an Atlas activity (``atlas``, ``dataset`` with an optional ``content``), a proxy,
        an input-output estimate (``io``, ADR 0062: ``open:<id>``, its ``atlas check`` starting
        with ``IO_LABEL``) or an open background activity (``open:<id>``, or ``open:<id>:<location>`` for one that
        follows the site: the default site location when the activity has it, else the entry's
        ``fallback``; ``atlas open fallback`` tells the installer which location to take where
        the install site has no version)."""
        target = entry["open"]
        unit = entry["activity"]["unit"]
        if "proxy" in target:
            return self._proxy_target(target["proxy"])
        if "io" in target:
            oid = target["io"]
            chosen = self.open_activities[oid][0]
            io = chosen["input_output"]
            self.open_used.add(oid)
            return {
                "name": chosen["name"], "reference product": chosen["reference_product"], "unit": chosen["unit"], "location": chosen["location"],
                "database": self.db_name, "atlas location rule": "fixed", "atlas code": f"open:{oid}", "atlas link": "open",
                "atlas check": f"{IO_LABEL}: {io['model']} sector {io['sector']} ({io['sector_name']}, {io['region']}), {io['price']['value']:g} {io['currency']} per {chosen['unit']}",
            }
        if "activity" in target:
            oid = target["activity"]
            versions = {a["location"]: a for a in self.open_activities[oid]}
            site = _follows_site(entry)
            location = (self.mappings["default_site_location"] if self.mappings["default_site_location"] in versions else target["fallback"]) if site else next(iter(versions))
            chosen = versions[location]
            self.open_used.add(oid)
            if site and location != self.mappings["default_site_location"]:
                self.open_fallbacks[tid] = f"{oid} ({target['fallback']})"
            return {
                "name": chosen["name"], "reference product": chosen["reference_product"], "unit": chosen["unit"], "location": location,
                "database": self.db_name, "atlas location rule": "site" if site else "fixed", **({"atlas open fallback": target["fallback"]} if site else {}),
                "atlas code": f"open:{oid}:{location}" if oid in self.open_site else f"open:{oid}", "atlas link": "open",
            }
        if "atlas" in target:
            row = self.open_atlas_row(target["atlas"], entry)
            chemical, _, grade = target["atlas"].partition("/")
            kind = "market" if row.get("market") else "plant"
        else:
            row = self.by_dataset[(target["dataset"]["path"], target["dataset"]["product"])]
            chemical, grade, kind = row.get("chemical"), row.get("grade"), "pinned"
        if row["unit"] != unit:
            raise BuildError(f"{where}: the open target of {tid!r} is {row['code']}, in {row['unit']}, but the entry is in {unit} (ADR 0052)")
        check = self.check(chemical, grade or None, row, kind)
        found = {**self._own(row), "atlas location rule": "fixed", "atlas code": row["code"], "atlas link": "open", "atlas check": check["text"]}
        if target.get("content"):
            label = f"{target['dataset']['path']}#{target['dataset']['product']}"
            if unit != "kilogram":
                raise BuildError(f"{where}: the open target of {tid!r} counts a content of {label}, which is in {unit}: a mass fraction scales kilogram only (ADR 0043)")
            problem = self.content_problem(row, target["dataset"]["product"], target["content"])
            if problem:
                raise BuildError(f"{where}: the open target of {tid!r}, {label}: {problem} (ADR 0043)")
            fraction = target["content"]["fraction"]
            found.update({"amount factor": 1.0 / fraction, "atlas content": f"counts {target['content']['component']}: {label} holds {fraction:g} mass fraction of it (its stated composition), so {1.0 / fraction:.6g} kg of the product per kg (ADR 0043)"})
        return found

    def released_unchanged(self, exchange: dict, override: dict, where: str) -> str:
        """ADR 0056: an output released to the environment as the very substance the plant took in
        (inerting nitrogen vented unchanged) is the pass-through ``override['pass_through']`` names:
        not exported, with that entry's curated decision. Only an output, and only when its stated
        composition, if any, is that component alone."""
        component = override["pass_through"]
        if component not in self.mappings["pass_through"]:
            raise BuildError(f"{where}: its override names pass_through {component!r}, which is not an entry of lci/mappings.yaml pass_through (curate the decision there)")
        if exchange["type"] != "output":
            raise BuildError(f"{where}: a pass_through override on an exchange of type {exchange['type']}: it applies only to an output released unchanged (ADR 0056)")
        fractions = (exchange.get("composition") or {}).get("fractions") or {}
        others = sorted(c for c, f in fractions.items() if c != component and float(f) > 0)
        if others:
            raise BuildError(f"{where}: its override releases it unchanged as {component}, but its stated composition also has {', '.join(others)} (ADR 0056)")
        if not any(c == component and float(f) > 0 for c, f in fractions.items()) and not exchange["key"].startswith("disposal:consumable."):
            # without a stated composition only a consumable's own disposal is known to be that consumable
            # (a vent without one could carry anything: its VOC would be hidden)
            raise BuildError(
                f"{where}: its override releases it unchanged as {component}, but it states no composition of {component} and is not a "
                "consumable's own disposal (disposal:consumable.*): state the composition (ADR 0056)"
            )
        decision = " ".join(self.mappings["pass_through"][component]["decision"].split())
        why = " ".join(str(override.get("source", "")).split())
        return f"{exchange['key']} (released unchanged as {component}, pass-through: {decision}" + (f" {why})" if why else ")")

    def internal(self, dataset: Dataset, exchange: dict, override: dict, where: str) -> str:
        """ADR 0056: a flow between two parts of the same plant (heat of its own boiler, a vent to
        its own adsorber) whose burden the dataset already counts in other exchanges, named in
        ``override['internal']['counted_by']``: not exported, so the burden is not counted twice."""
        counted = list(override["internal"]["counted_by"])
        keys = {e["key"] for e in dataset.data["exchanges"]}
        if exchange["key"] in counted:
            raise BuildError(f"{where}: its internal override names the exchange itself in counted_by (ADR 0056)")
        missing = [k for k in counted if k not in keys]
        if missing:
            raise BuildError(f"{where}: its internal override is counted by {', '.join(missing)}, which dataset {dataset.data['id']} does not have (ADR 0056)")
        if exchange["type"] not in ("input", "output"):
            raise BuildError(f"{where}: an internal override on an exchange of type {exchange['type']}: it applies to a technosphere input or output only (ADR 0056)")
        # what counts the burden must itself be counted: a nonzero exchange the build exports, not
        # another internal or released-unchanged flow (two internals naming each other drop both)
        by_key = {e["key"]: e for e in dataset.data["exchanges"]}
        pid = dataset.path.split("/")[1] if dataset.path.startswith("processes/") else ""
        for key in counted:
            other = by_key[key]
            other_override = self.mappings["exchanges"].get(f"{pid}/{key}") or self.mappings["exchanges"].get(key) or {}
            if float(other["amount"]) == 0.0:
                raise BuildError(f"{where}: its internal override is counted by {key}, whose amount is 0: it counts nothing (ADR 0056)")
            if other.get("free") or other_override.get("internal") or other_override.get("pass_through"):
                raise BuildError(f"{where}: its internal override is counted by {key}, which is itself not exported (free, internal or released unchanged) (ADR 0056)")
        return f"{exchange['key']} (internal to the plant, its burden counted by {', '.join(counted)}: {' '.join(str(override.get('source', '')).split())})"

    def resolve(self, process: Process, dataset: Dataset, exchange: dict) -> tuple[str, dict | str]:
        """``("skip", why)``, ``("excluded", why)``, ``("technosphere", fields)`` or ``("biosphere", fields)``."""
        where = f"{dataset.path} {exchange['key']}"
        unit = BW_UNITS[exchange["unit"]]
        link = exchange.get("link") or {}
        override = self.mappings["exchanges"].get(f"{process.pid}/{exchange['key']}") or self.mappings["exchanges"].get(exchange["key"]) or {}
        if override.get("content") and (exchange.get("free") or exchange["type"] != "input"):
            # ADR 0043: checked before any skip or biosphere link, which would otherwise ignore the content silently
            what = f"a free {exchange['type']}" if exchange.get("free") else ("an " if exchange["type"][0] in "aeiou" else "a ") + exchange["type"]
            raise BuildError(
                f"{where}: a content on {what}: a content counts a component of an Atlas product the exchange takes in, "
                "so it applies to a linked input only, never to a free exchange, an output, an emission or a resource (ADR 0043)"
            )
        if override.get("biosphere") and (exchange.get("free") or exchange["type"] not in ("emission", "resource")):
            # ADR 0053: refused before any skip, which would otherwise ignore it silently
            what = f"a free {exchange['type']}" if exchange.get("free") else ("an " if exchange["type"][0] in "aeiou" else "a ") + exchange["type"]
            raise BuildError(f"{where}: a biosphere override on {what}: it names the elementary flow of a linked emission or resource only (ADR 0053)")
        if exchange.get("free"):
            if exchange["type"] == "emission":
                component = _name(exchange)
                if component not in self.mappings["pass_through"]:
                    raise BuildError(f"{where}: free emission of {component} is not in lci/mappings.yaml pass_through (curate the decision there)")
                return "skip", f"{exchange['key']} (pass-through: {self.mappings['pass_through'][component]['decision'].strip()})"
            return "skip", f"{exchange['key']} (free: {exchange.get('source') or 'no burden'})"
        if exchange["type"] == "output" and not link and str(exchange.get("source", "")).startswith(RELEASED):
            return "skip", f"{exchange['key']} (released to the environment: counted by its emission:* exchanges)"
        if exchange["type"] == "input" and not link and not override and str(exchange.get("source", "")).startswith(TAKEN):
            # ADR 0044: core counts an input taken from nature by its resource:* exchanges
            return "skip", f"{exchange['key']} (taken from nature: counted by its resource:* exchanges)"
        if override.get("pass_through"):
            return "skip", self.released_unchanged(exchange, override, where)
        if override.get("internal"):
            return "skip", self.internal(dataset, exchange, override, where)

        if override.get("use"):
            if not self.known(override["use"]):
                raise BuildError(f"{where}: override uses unknown technosphere entry {override['use']!r}")
            self.refuse_supply(exchange, override["use"], where, "its override uses")
            use = self.level(override["use"], exchange)  # ADR 0049: the level that serves it
            refusal = self.range_refusal(use, exchange)
            if refusal:
                raise BuildError(f"{where}: its override uses {override['use']!r}, which is outside its operating range: {refusal} (ADR 0048)")
            return self.link(use, unit, where, exchange["key"])
        if override.get("dataset"):  # the mappings' form of link.dataset: a chosen Atlas producer
            link = {"dataset": override["dataset"]}
        content = override.get("content") if override.get("dataset") else None  # ADR 0043

        if exchange["type"] in ("emission", "resource"):
            return "biosphere", self.elementary(exchange, where, override.get("biosphere"))

        if link.get("biosphere"):
            flow = link["biosphere"]
            return "biosphere", {"name": flow["name"], "categories": list(flow.get("categories") or []), "unit": unit}
        if link.get("activity"):
            if self.background == "open":
                raise OpenGap(f"{where}: no open target: the dataset links the background activity {link['activity'].get('name')!r} by name (link.activity)", frozenset())
            activity = link["activity"]
            location = activity.get("location")
            return "technosphere", {
                "name": activity["name"],
                "reference product": activity.get("reference_product") or "",
                "unit": unit,
                "location": location or self.mappings["default_site_location"],
                "atlas location rule": "fixed" if location else "site",
            }
        if link.get("dataset"):
            ref = link["dataset"]
            product = ref["product"] if ":" in ref["product"] else f"product:{ref['product']}"
            row = self.by_dataset.get((str(PurePath(ref["path"])), product))
            if row is None:
                raise BuildError(f"{where}: link.dataset {ref['path']}#{product} is not an exported Atlas dataset of this library")
            if row["unit"] != unit:
                raise BuildError(f"{where}: link.dataset {ref['path']}#{product} is in {row['unit']}, but the exchange is in {unit}")
            refusal = carrier_refusal(exchange.get("carrier"), row.get("carrier"))
            if refusal:
                raise BuildError(f"{where}: link.dataset {ref['path']}#{product} is outside its operating range: {refusal}")
            if _outgoing(exchange) and not self.service(row.get("chemical")):
                raise BuildError(
                    f"{where}: an output, but linked to the Atlas product {ref['path']}#{product} ({row.get('chemical') or 'no chemical'}), "
                    "which is not a treatment service: the output would be booked as bought in (#596, ADR 0042)"
                )
            target = {**self._own(row), "atlas location rule": "fixed", "atlas code": row["code"], "atlas link": "pinned"}
            if content:
                target.update(self.counted(exchange, row, ref["path"], product, content, where))
            return "technosphere", target

        chemical = _chemical(process, exchange, self.mappings, self.registry)
        if self.known(chemical):
            if _outgoing(exchange) and not self.takes_output(chemical):
                # the inventory key names the output's substance, not where it goes (ADR 0042)
                raise GapError(
                    f"{where}: an output of {chemical!r}, whose mapping is a supply: an output is never linked to it (it would be "
                    f"booked as bought in, #596); map it to a treatment entry or a cut-off exclusion in the process's {PROCESS_MAPPINGS}",
                    "technosphere",
                )
            tid = self.level(chemical, exchange)  # ADR 0049: the level that serves it
            self.refuse_range(tid, exchange, where)
            return self.link(tid, unit, where, exchange["key"])
        factor = link.get("factor")
        if self.known(factor):
            self.refuse_supply(exchange, factor, where, "its link.factor names")
            tid = self.level(factor, exchange)
            self.refuse_range(tid, exchange, where)
            return self.link(tid, unit, where, exchange["key"])
        tried = ", ".join(x for x in (f"chemical {chemical!r}" if chemical else "", f"factor {factor!r}" if factor else "") if x) or "no chemical slug or factor id"
        raise GapError(f"{where}: no mapping ({tried}); add it to lci/mappings.yaml technosphere or to the process's {PROCESS_MAPPINGS} exchanges", "technosphere", unmapped=True)

    def content_problem(self, provider: dict, product: str, content: dict) -> str | None:
        """What is wrong with *content* (``{component, fraction}``) as a part of the Atlas product
        *product* of the activity row *provider*, or None: the component must be in the
        composition the product exchange states, with that mass fraction within
        ``CONTENT_TOLERANCE``. A component the composition does not state, or a product without
        a composition, cannot be checked, so it is a problem too (ADR 0039, ADR 0043): a fraction
        is checked, never taken on trust."""
        dataset = self.datasets.get(provider["code"])
        exchange = next((e for e in (dataset.data["exchanges"] if dataset else []) if e["key"] == product), None)
        stated = ((exchange or {}).get("composition") or {}).get("fractions") or {}
        component, fraction = content["component"], content["fraction"]
        if component not in stated:
            states = f"states {', '.join(sorted(stated))}" if stated else "states no composition"
            return f"content {component} {fraction:g}, but the product's composition {states}, not {component}: the fraction cannot be checked"
        if abs(float(stated[component]) - fraction) > CONTENT_TOLERANCE:
            return f"content {component} {fraction:g}, but the product's composition states {float(stated[component]):g}"
        return None

    def counted(self, exchange: dict, provider: dict, path: str, product: str, content: dict, where: str) -> dict:
        """An exchange override's ``content`` (ADR 0043): the exchange counts the component
        ``content.component`` of the linked Atlas product *product* of *path* (its activity row
        *provider*), a mixture that holds it at ``content.fraction``. Checked: the exchange is an
        input (``resolve`` refuses a content on a free exchange, an output, an emission or a
        resource before anything else); the product is in kilogram; the fraction is the one the
        product's composition states (``content_problem``); and the exchange's own stated
        composition, if it states one, is that component alone (by its key in either case, or its
        formula), so that its amount is the component's mass. Returns the ``amount factor`` (1/fraction kg of the product per kg
        of the component) and the ``atlas content`` text."""
        component, fraction = content["component"], content["fraction"]
        label = f"{path}#{product}"
        # resolve() has refused a content on anything but a linked input already
        if provider["unit"] != "kilogram":
            raise BuildError(f"{where}: a content on {label}, which is in {provider['unit']}: a mass fraction scales kilogram only (ADR 0043)")
        problem = self.content_problem(provider, product, content)
        if problem:
            raise BuildError(f"{where}: linked to {label}: {problem} (ADR 0043)")
        dataset = self.datasets.get(provider["code"])
        stated = next((e for e in (dataset.data["exchanges"] if dataset else []) if e["key"] == product), {})
        formula = ((stated.get("composition") or {}).get("formulas") or {}).get(component)
        own = (exchange.get("composition") or {}).get("fractions") or {}
        if own:
            formulas = (exchange.get("composition") or {}).get("formulas") or {}
            same = [k for k in own if k.lower() == component.lower() or (formula and formulas.get(k) == formula)]
            counted = sum(float(own[k]) for k in same)
            if abs(counted - 1.0) > CONTENT_TOLERANCE:
                states = ", ".join(f"{k} {float(v):g}" for k, v in sorted(own.items()))
                raise BuildError(
                    f"{where}: a content {component} on {label}, but the exchange's own composition states {states}, not {component} alone: "
                    "a content says the exchange counts the component's mass (ADR 0043)"
                )
        factor = 1.0 / fraction
        text = (
            f"counts {component}: {label} holds {fraction:g} mass fraction of it (its stated composition), "
            f"so {factor:.6g} kg of the product per kg of {component} (ADR 0043)"
        )
        return {"amount factor": factor, "atlas content": text}

    def elementary(self, exchange: dict, where: str, named: str | None = None) -> dict:
        """The biosphere flow of an emission or a resource, by the first of: its biosphere3
        identity (``flow:``; a curated ``biosphere:`` entry keyed by that UUID may
        correct the name and categories), ``link.biosphere``, the curated ``biosphere:`` entry
        *named* by its override (ADR 0053), the entry of its component (``<component>/<origin>``,
        else ``<component>``), the entry of its receiving compartment and CAS number
        (``<compartment>:<CAS>/<origin>``, else ``<compartment>:<CAS>``; only when the dataset
        states the compartment, ADR 0053). A curated entry to another compartment than the one
        the exchange states is an error. The result carries ``amount factor`` (the list's unit
        per unit of the exchange; the caller removes it)."""
        link = exchange.get("link") or {}
        unit = exchange["unit"]
        identity = next((f for f in _flow_identities(exchange) if f.get("list") == "biosphere3" and f.get("uuid")), None)
        if identity and named:
            raise BuildError(f"{where}: its override names biosphere entry {named!r}, but the dataset gives the flow's biosphere3 identity {identity['uuid']}: the override cannot apply (ADR 0053)")
        if identity:
            entry = self.mappings["biosphere"].get(identity["uuid"])
            flow = entry["flow"] if entry else identity
            if not flow.get("name") or not flow.get("categories"):
                raise BuildError(f"{where}: flow identity {identity['uuid']} has no name and categories (give them in the dataset, or in lci/mappings.yaml biosphere)")
            list_unit, factor = UNIT_SCALING[identity.get("unit") or unit]
            per_unit = float(identity.get("per_unit", 1.0))
            if unit == "kg":
                # per_unit is the list's unit per kg of the exchange: water's m3 per kg, and also a
                # kg-to-kg conversion when the exchange counts a model substance (CH2O, H3PO4) and the
                # flow another (COD, phosphate); equal units do not make it 1 (#695)
                amount_factor = per_unit * factor
            elif unit == list_unit:
                amount_factor = 1.0  # the amount is already in the list's unit; per_unit is per kg
            else:
                raise BuildError(
                    f"{where}: flow identity {identity['uuid']} is in {list_unit} (per_unit {per_unit:g} per kg) but the exchange is in {unit}: "
                    "state the amount in kg or in the list's unit"
                )
            return {
                "name": flow["name"],
                "categories": list(flow["categories"]),
                "unit": BW_UNITS[list_unit],
                "atlas flow uuid": identity["uuid"],
                "amount factor": amount_factor,
            }
        if link.get("biosphere"):
            if named:
                raise BuildError(f"{where}: its override names biosphere entry {named!r}, but the dataset links the flow itself (link.biosphere): the override cannot apply (ADR 0053)")
            flow = link["biosphere"]
            return {"name": flow["name"], "categories": list(flow.get("categories") or []), "unit": BW_UNITS[unit], "amount factor": 1.0}
        component = _name(exchange)
        # the carbon origin (fossil, biogenic) is core's Elementary.origin; the exchange's own `origin` is
        # where its number comes from (measured, simulated, literature), not the carbon's origin
        stated_origin = (link.get("elementary") or {}).get("origin")
        origin = stated_origin or "fossil"
        compartment = _stated_compartment(exchange)
        cas = _cas(exchange.get("cas"))
        biosphere = self.mappings["biosphere"]
        elsewhere: list[str] = []
        if named:
            entry, key = biosphere.get(named), named
            if entry is None:
                raise BuildError(f"{where}: its override names biosphere entry {named!r}, which is not in lci/mappings.yaml biosphere (ADR 0053)")
            _, named_cas, named_origin = _biosphere_key(named)
            if named_cas and cas and named_cas != cas:
                raise BuildError(f"{where}: its override names biosphere entry {named!r}, of CAS {named_cas}, but the exchange is CAS {cas} (ADR 0053)")
            if named_origin and stated_origin and named_origin != stated_origin:
                raise BuildError(f"{where}: its override names biosphere entry {named!r}, of origin {named_origin}, but the exchange states origin {stated_origin} (ADR 0053)")
            if (entry["flow"]["categories"][0] == COMPARTMENT_CATEGORY["resource"]) != (exchange["type"] == "resource"):
                raise BuildError(
                    f"{where}: its override names biosphere entry {named!r}, a flow to {entry['flow']['categories'][0]}, for an exchange of type "
                    f"{exchange['type']}: an emission takes a flow to air, water or soil, a resource a natural resource (ADR 0053)"
                )
        else:
            candidates = [f"{component}/{origin}", component]
            if compartment and cas:
                # ADR 0053: by the exchange's own identity, as core's crosswalk (CAS, compartment, origin)
                candidates += [f"{compartment}:{cas}/{origin}", f"{compartment}:{cas}"]
            # an entry keyed by component id is to one compartment: it does not apply to an exchange
            # that states another (ADR 0053)
            elsewhere = [k for k in candidates if k in biosphere and compartment and biosphere[k]["flow"]["categories"][0] != COMPARTMENT_CATEGORY[compartment]]
            key = next((k for k in candidates if k in biosphere and k not in elsewhere), None)
            entry = biosphere.get(key) if key else None
        if entry is None:
            if not cas:
                looked = ""
            elif compartment:
                looked = f" (nor CAS {cas} to {compartment})"
            else:
                looked = f" (CAS {cas} is not looked up: the dataset states no receiving compartment; an override may name an entry)"
            if elsewhere:
                looked += "; " + ", ".join(f"biosphere.{k} is to {biosphere[k]['flow']['categories'][0]}" for k in elsewhere) + f", the exchange to {compartment}"
            raise GapError(
                f"{where}: {exchange['type']} of {component} ({origin}) has no biosphere3 flow identity and is not in lci/mappings.yaml biosphere{looked}",
                "biosphere",
                unmapped=True,
            )
        if compartment and entry["flow"]["categories"][0] != COMPARTMENT_CATEGORY[compartment]:
            raise BuildError(
                f"{where}: lci/mappings.yaml biosphere.{key} is a flow to {entry['flow']['categories'][0]}, but the exchange states compartment {compartment} (link.elementary): "
                "name an entry of that compartment (ADR 0053)"
            )
        flows = _entry_flows(entry)
        basis = entry.get("basis")
        if basis and unit != "kg":
            raise BuildError(f"{where}: lci/mappings.yaml biosphere.{key} scales or splits the exchange by mass (basis {basis}), but the exchange is in {unit} (ADR 0055)")
        # ADR 0055: the flow of the sub-compartment the dataset states, where the entry lists it; else the entry's own
        subcompartment = (link.get("elementary") or {}).get("subcompartment")
        parts = []
        for flow, factor, variants in flows:
            # basis volume: the flow is in m3 (biosphere3's Water to air), the exchange in kg, the factor m3 per kg
            part = {"name": flow["name"], "categories": list(flow["categories"]), "unit": BW_UNITS["m3"] if basis == "volume" else BW_UNITS[unit], "amount factor": factor}
            uuid = flow.get("uuid")
            if compartment and subcompartment in variants:
                part["categories"] = [flow["categories"][0], SUBCOMPARTMENT_CATEGORY[(compartment, subcompartment)]]
                uuid = variants[subcompartment]
            if uuid:
                part["atlas flow uuid"] = uuid
            if basis:
                how = f"{ENTRY_BASIS[basis]}: {' '.join(entry['reaction'].split())}" if basis == "reaction" else ENTRY_BASIS[basis]
                part["atlas split"] = f"{factor:.6g} kg per kg of {component} (biosphere.{key}, {how}; ADR 0055)"
            parts.append(part)
        found = parts[0]
        if len(parts) > 1:
            found["_more"] = parts[1:]  # build_activities exports one exchange per further flow
        return found

    def _own(self, row: dict) -> dict:
        return {"name": row["name"], "reference product": row["reference product"], "unit": row["unit"], "location": row["location"], "database": self.db_name}

    def atlas_alternative(self, process: Process, exchange: dict, unit: str, location: str | None = None, chemical: str | None = None) -> AtlasChoice | None:
        """The Atlas activity this exchange links to with ``prefer_atlas``: the market of its grade
        (``markets.choose``) when one exists, else the plant; and the plant beside a market, for
        pinning. The exchange is an input, or an output of a utility (a service such as cooling
        or wastewater treatment), unless its override in the mappings says ``atlas: false``.
        Plants are the producers of the exchange's chemical in other processes, a producer of the
        grade the input names first (then only producers of that grade compete), then by process
        id, the study's dataset before a design case's own within one process (ADR 0034), and
        name (deterministic; the other candidates are reported, so that a second producer
        never replaces the first silently). A producer of another grade than the one the input
        names is refused. *chemical* replaces the exchange's own (an estimate proxy's, ADR 0039)."""
        chemical = chemical or _chemical(process, exchange, self.mappings, self.registry)
        if not (exchange["type"] == "input" or (exchange["type"] == "output" and self.service(chemical))):
            return None
        override = self.mappings["exchanges"].get(f"{process.pid}/{exchange['key']}") or self.mappings["exchanges"].get(exchange["key"]) or {}
        if override.get("atlas") is False:
            return None
        wanted = process.grades.get(exchange["key"])
        candidates, refused = [], []
        for pid, row in self.producers.get(chemical or "", []):
            if pid == process.pid or row["unit"] != unit or row.get("exported_energy") or row.get("not_producer"):
                continue
            if wanted and row.get("grade") and row["grade"] != wanted:
                refused.append(f"{pid}: {row['name']} | {row['reference product']} (grade {chemical}/{row['grade']}, the input is {chemical}/{wanted})")
                continue
            candidates.append((pid, row))
        # a current producer of the grade the input names comes first (a deprecated dataset's last), then by process
        # id; within one process the study's dataset before a design case's own (ADR 0034), then by name
        candidates.sort(key=lambda c: (c[1].get("deprecated", False), not wanted or c[1].get("grade") != wanted,
                                       c[0], c[1].get("design_case") is not None, c[1]["name"]))  # fmt: skip
        if not candidates:
            return AtlasChoice(None, None, [], refused) if refused else None
        candidates = _closest_cold(exchange.get("carrier"), candidates)
        if wanted and candidates[0][1].get("grade") == wanted:
            # the grade decides: only other producers of the same grade compete
            candidates = [c for c in candidates if c[1].get("grade") == wanted]
        plant = candidates[0][1]
        others = candidates[1:]
        grade = wanted or plant.get("grade")
        markets, fallback = self.regional_markets(chemical or "", grade, unit, process.pid)
        region, reason = rg.resolve({self.market_rows[c]["location"]: c for c in markets}, location, self.hierarchy, self.market_rows[fallback]["location"] if fallback else None)
        row = next((self.market_rows[c] for c in markets if self.market_rows[c]["location"] == region), None) if region else None
        return AtlasChoice(row or plant, plant if row else None, others, refused, markets if row is None else [], markets, fallback,
                           {"requested": location, "used": region, "fallback": reason if markets else None, "markets": markets})

    def regional_markets(self, chemical: str, grade: str | None, unit: str, exclude: str) -> tuple[list[str], str | None]:
        """The exported markets of ``<chemical>/<grade>`` in *unit* an input of process *exclude*
        may link to by default (``markets.candidates``), by code, and the one any location may
        take when its chain finds none (``markets.anywhere``). The installer picks among them for
        the install location along the region hierarchy (ADR 0059)."""
        found = [m for m in mk.candidates(self.markets, chemical, grade, exclude) if m.code in self.market_rows and self.market_rows[m.code]["unit"] == unit]
        other = mk.anywhere(found)
        return [m.code for m in found], other.code if other else None

    def check(self, chemical: str | None, wanted: str | None, provider: dict, kind: str, need: dict | None = None) -> dict:
        """Compatibility of an Atlas-to-Atlas link: the provider's reference product
        grade and state, unit, system model, allocation and boundary. *kind* is ``market``,
        ``plant`` (no market of the grade), ``pinned`` (link.dataset), ``supply`` (a market's
        producer) or ``import`` (a consumption mix's other market). *need* is the consumer's
        carrier, checked against the provider's (a utility's operating range)."""
        checks: dict[str, dict] = {}
        ref = f"{provider['chemical']}/{provider['grade']}" if provider.get("grade") else provider.get("chemical") or provider["reference product"]
        if provider.get("chemical") and chemical and provider["chemical"] != chemical:
            checks["grade"] = {"status": "mismatch", "text": f"{ref} is not {chemical}"}
        elif not wanted:
            checks["grade"] = {"status": "note", "text": f"the input names {chemical or 'no chemical'} only; {ref} ({provider['reference product']}) is taken"}
        elif provider.get("grade") == wanted:
            checks["grade"] = {"status": "ok", "text": f"{ref} ({provider['reference product']})"}
        elif not provider.get("grade"):
            checks["grade"] = {"status": "note", "text": f"the provider names {ref} without a grade; the input is {chemical}/{wanted}"}
        else:
            checks["grade"] = {"status": "mismatch", "text": f"{ref}, the input is {chemical}/{wanted}"}
        checks["unit"] = {"status": "ok", "text": provider["unit"]}
        if need and provider.get("carrier"):
            refusal = carrier_refusal(need, provider["carrier"])
            checks["carrier"] = {"status": "mismatch", "text": refusal} if refusal else {"status": "ok", "text": f"{_carrier_text(need)} from {_carrier_text(provider['carrier'])}"}
        checks["system_model"] = {"status": "ok", "text": f"{self.model} (one database)"}
        if provider.get("market"):
            datasets = [self.datasets[c] for c in provider["suppliers"] if c in self.datasets]
        else:
            datasets = [self.datasets[provider["code"]]] if provider["code"] in self.datasets else []
        findings = [d for d in datasets if d.finding]
        methods = ", ".join(sorted({f"{d.allocation.get('method', 'mass')} ({d.rule})" for d in datasets})) or "none"
        checks["allocation"] = (
            {"status": "note", "text": f"{methods}; not shown to follow the hierarchy: {'; '.join(d.path for d in findings)}"}
            if findings else {"status": "ok", "text": methods}
        )
        if provider.get("market"):
            checks["boundary"] = {"status": "ok", "text": f"delivered ({provider['layer']}, {provider['location']}: transport and losses included)"}
        elif kind == "supply":
            checks["boundary"] = {"status": "ok", "text": "plant gate, into the market"}
        elif provider.get("chemical") in self.utilities and kind == "plant":
            checks["boundary"] = {"status": "note", "text": "plant gate of a site utility: no utility market yet (docs/markets.md)"}
        elif kind == "pinned":
            checks["boundary"] = {"status": "note", "text": "plant gate (pinned): no distribution or losses; the consumer's dataset counts its delivery"}
        else:
            checks["boundary"] = {"status": "note", "text": "plant gate: no market of this grade, so no distribution or losses"}
        compatible = all(c["status"] != "mismatch" for c in checks.values())
        text = ("compatible" if compatible else "INCOMPATIBLE") + ": " + "; ".join(f"{k.replace('_', ' ')} {v['text']}" for k, v in checks.items())
        return {"checks": checks, "compatible": compatible, "text": text}


@dataclass
class AtlasChoice:
    """The Atlas activity an input links to by default (a market, else a plant), the plant for
    pinning when the default is a market, the other plants and the refused ones (another grade),
    and the regional markets left unchosen (several, none for the consumer's region)."""

    target: dict | None
    plant: dict | None
    others: list[tuple[str, dict]]
    refused: list[str]
    unchosen: list[str] = field(default_factory=list)
    #: ADR 0059: the regional markets of the input's product (codes), the one any location may
    #: take (``markets.anywhere``), and the region requested and used, with the fallback's reason
    markets: list[str] = field(default_factory=list)
    fallback: str | None = None
    region: dict | None = None


# --- activities ------------------------------------------------------------------------------


def pedigree_gsd2(scores: list[int], basic: float) -> float:
    """The squared geometric standard deviation of pedigree *scores* on a *basic* uncertainty,
    combined as in ecoinvent: ``exp(sqrt(ln(basic)^2 + sum(ln(U_i)^2)))`` (core's
    ``foundation.uncertainty.pedigree_gsd2``)."""
    terms = [math.log(basic) ** 2] + [math.log(factors[score - 1]) ** 2 for (_, factors), score in zip(PEDIGREE_FACTORS, scores, strict=True)]
    return math.exp(math.sqrt(sum(terms)))


def _uncertainty(exchange: dict, amount: float) -> dict:
    """A lognormal gsd2 as Brightway's lognormal (type 2): loc ln(amount), scale ln(gsd2)/2.
    The exchange's own lognormal (a gsd2, or pedigree scores on a basic uncertainty) comes first,
    then the gsd2 of its pedigree (no exchange of a v2 dataset goes without one); the
    study's default distributions (lca.yaml) are not known to the dataset. Another distribution
    kind of the exchange (normal, triangular, uniform) is not exported; ``build`` warns."""
    given = exchange.get("uncertainty") or {}
    pedigree = exchange.get("pedigree") or {}
    if given:
        gsd2 = given.get("gsd2")
        if given.get("distribution", "lognormal") == "lognormal" and not gsd2 and given.get("pedigree"):
            gsd2 = pedigree_gsd2(given["pedigree"], given["basic"]) if given.get("basic") else None
        if given.get("distribution", "lognormal") != "lognormal":
            gsd2 = None
    elif pedigree.get("scores"):
        gsd2 = pedigree_gsd2(pedigree["scores"], exchange["basic_uncertainty"])
    else:
        gsd2 = None
    if not gsd2 or amount == 0:
        return {}
    # a negative amount (a credit of the substitution variant) is the lognormal of its magnitude
    # with Brightway's (stats_arrays) ``negative`` flag
    spec = {"uncertainty type": 2, "loc": _number(math.log(abs(amount))), "scale": _number(math.log(gsd2) / 2)}
    if amount < 0:
        spec["negative"] = True
    return spec


def _pedigree_column(exchange: dict) -> dict:
    """The five scores as ``"r,c,t,g,f"`` (reliability, completeness, temporal, geographical,
    further technological correlation); the installer turns them into Brightway's ``pedigree``."""
    scores = (exchange.get("pedigree") or {}).get("scores")
    return {"atlas pedigree": ",".join(str(x) for x in scores)} if scores else {}


def _carrier_text(carrier: dict | None) -> str:
    """An energy carrier as one line: kind, temperature, pressure, level, LHV."""
    if not carrier:
        return ""
    parts = [carrier["kind"]]
    if carrier.get("level"):
        parts.append(str(carrier["level"]))
    if carrier.get("temperature") is not None:
        parts.append(f"{carrier['temperature']:g} degC")
    if carrier.get("pressure") is not None:
        parts.append(f"{carrier['pressure']:g} bar(a)")
    if carrier.get("lhv") is not None:
        parts.append(f"LHV {carrier['lhv']:g} MJ/kg")
    return ", ".join(parts)


def _closest_cold(need: dict | None, candidates: list[tuple[str, dict]]) -> list[tuple[str, dict]]:
    """The Atlas producers of cold (*candidates*, in their order) that serve a cold *need* at the
    closest level (ADR 0049): of those whose carrier serves it, the ones at the warmest supply
    temperature, so that a brine plant at -30 degC is not chosen for a duty at 10 degC and two
    producers of one level still compete. A need without a temperature takes the warmest level,
    as its background link takes the entry itself, not a level. Unchanged for a need of another
    kind, when a candidate is not cold at a stated temperature, or when none serves (the range
    check then refuses the link)."""
    if need and need.get("kind") != "cold":
        return candidates
    if any((c[1].get("carrier") or {}).get("kind") != "cold" or c[1]["carrier"].get("temperature") is None for c in candidates):
        return candidates
    serving = [c for c in candidates if not carrier_refusal(need, c[1]["carrier"])]
    if not serving:
        return candidates
    warmest = max(c[1]["carrier"]["temperature"] for c in serving)
    return [c for c in serving if c[1]["carrier"]["temperature"] == warmest]


def carrier_refusal(need: dict | None, supply: dict | None) -> str | None:
    """Why a utility product with carrier *supply* cannot serve an exchange with carrier *need*,
    or None when it can or when either states no carrier (then there is nothing to check).

    The supply is a level: steam at its pressure serves steam at that pressure or below (let
    down, never raised) and heat up to its temperature; heat serves heat up to its temperature;
    cold (chilled or cooling water) serves a need at its temperature or warmer. Other kinds serve
    only their own kind."""
    if not need or not supply:
        return None
    nk, sk = need.get("kind"), supply.get("kind")

    def above(field: str, unit: str) -> str | None:
        n, s = need.get(field), supply.get(field)
        if n is not None and s is not None and n > s:
            return f"{nk} at {n:g} {unit} is above the supply's {s:g} {unit}"
        return None

    if sk == "steam" and nk == "steam":
        return above("pressure", "bar(a)") or above("temperature", "degC")
    if sk in ("steam", "heat") and nk == "heat":
        return above("temperature", "degC")
    if sk == "cold" and nk == "cold":
        n, s = need.get("temperature"), supply.get("temperature")
        if n is not None and s is not None and n < s:
            return f"cold at {n:g} degC is below the supply's {s:g} degC"
        return None
    if nk != sk:
        return f"a {nk} exchange cannot take {sk}"
    return None


def _state_text(state: dict | None) -> str:
    """A product's state as one line: phase, pressure, temperature, purity, grade."""
    if not state:
        return ""
    parts = [state["phase"]] if state.get("phase") else []
    if state.get("pressure") is not None:
        parts.append(f"{state['pressure']:g} bar(a)")
    if state.get("temperature") is not None:
        parts.append(f"{state['temperature']:g} degC")
    if state.get("purity") is not None:
        parts.append(f"{state['purity'] * 100:g} % {state.get('component') or 'main component'} ({state.get('basis') or 'basis not stated'})")
    if state.get("grade"):
        parts.append(f"grade {state['grade']}")
    return ", ".join(parts)


def design_case(dataset: Dataset) -> str | None:
    """The design case of a dataset that ``cheme assess lca --write --case <case>`` generated
    into ``lca/datasets/`` (ADR 0034: core ADR 0045's ``provenance.case``), else None. The
    study's own ``lca/dataset.yaml`` is never a case dataset, whatever case it was derived from."""
    if PurePath(dataset.path).name == "dataset.yaml" and PurePath(dataset.path).parent.name == "lca":
        return None
    provenance = dataset.data.get("provenance") or {}
    if provenance.get("generator") != "cheme assess lca":
        return None
    case = provenance.get("case")
    return str(case) if case else None


def grade_carrier(chemical: str | None, grade: str | None, graded: dict | None) -> dict | None:
    """The carrier of a steam product counted in kg whose dataset states none, from its registry
    grade's state (ADR 0044): core writes a carrier only for an energy terminal, so a Tier 2
    steam producer (utility-steam-ng-boiler) would otherwise lose its operating range. Only
    steam with a grade pressure in bar(a); None for anything else."""
    if chemical != "steam" or not graded:
        return None
    state = graded.get("state") or {}
    pressure, temperature = state.get("pressure") or {}, state.get("temperature") or {}
    if pressure.get("unit") not in ("bara", "bar(a)") or pressure.get("value") is None:
        return None
    carrier = {"kind": "steam", "pressure": float(pressure["value"])}
    if temperature.get("unit") == "degC" and temperature.get("value") is not None:
        carrier["temperature"] = float(temperature["value"])
    carrier["source"] = f"registry grade steam/{grade} (chemicals/chemicals.yaml): the dataset's product states no carrier (ADR 0044)"
    return carrier


def flow_chemical(process: Process, case: str | None, key: str) -> tuple[str | None, str | None]:
    """The chemical and grade of an inventory key: a design case's own (a process.yaml flow with
    ``case:``, ADR 0061) where it names one, else the process's."""
    if case and key in process.case_chemicals.get(case, {}):
        return process.case_chemicals[case][key], process.case_grades.get(case, {}).get(key)
    return process.chemicals.get(key), process.grades.get(key)


def _product_rows(process: Process, dataset: Dataset, products: reg.Registry, all_products: bool = False) -> list[dict]:
    """One row per allocated product (with *all_products*, also those with a share of 0, for the
    multi-output formats). Its reference product is the registry grade's name when the flow has
    a grade, else the substance's name with the exchange title. The activity's name is the
    process's title, with ", case <case>" for a design case's own dataset (ADR 0034), so that two
    designs of one process never share a name, reference product, location and unit."""
    rows = []
    location = dataset.data.get("location") or "GLO"
    case = design_case(dataset)
    title_of_process = process.manifest["title"] + (f", case {case}" if case else "")
    for exchange in dataset.data["exchanges"]:
        if exchange["type"] != "product" or (dataset.shares.get(exchange["key"], 0.0) <= 0 and not all_products):
            continue
        chemical, grade = flow_chemical(process, case, exchange["key"])
        title = exchange.get("title") or _name(exchange)
        name = (products.chemicals.get(chemical or "") or {}).get("name", chemical or "")
        graded = products.grade(chemical or "", grade)
        if graded:
            product = graded["name"]
        else:
            product = title if not name or name.lower() in title.lower() else f"{name}, {title}"
        rows.append(
            {
                "code": f"{process.pid}:{dataset.data['id']}:{exchange['key']}",
                "name": title_of_process + (f" [superseded by {dataset.successor['id']} {dataset.successor['version']}]" if dataset.successor else ""),
                "reference product": product,
                "unit": BW_UNITS[exchange["unit"]],
                "location": location,
                "key": exchange["key"],
                "amount": float(exchange["amount"]),
                "chemical": chemical,
                "grade": grade,
                "state": _state_text(exchange.get("state")),
                "carrier": exchange.get("carrier") or grade_carrier(chemical, grade, graded),
                "deprecated": bool(dataset.data.get("superseded_by")),
                # a design case's own dataset (ADR 0034): never the default Atlas link of its product
                "design_case": case,
                "superseded_by": _successor_text(dataset.successor, exchange["key"]) if dataset.successor else None,
            }
        )
    return rows


def property_checks(process: Process, dataset: Dataset, products: reg.Registry, mappings: dict, report: Report) -> list[dict]:
    """Each product's allocation properties (exergy, energy) against the registry grade's or
    substance's (``registry.compare_property``; a product not counted in kg is ``unchecked``,
    as the registry's values are per kg). A mismatch is a warning unless
    ``lci/mappings.yaml`` gives the exchange a ``properties_reason``; then it is ``overridden``."""
    checks = []
    for exchange in dataset.data["exchanges"]:
        chemical, grade = flow_chemical(process, design_case(dataset), exchange["key"])
        if exchange["type"] != "product" or chemical not in products.chemicals:
            continue
        override = mappings["exchanges"].get(f"{process.pid}/{exchange['key']}") or mappings["exchanges"].get(exchange["key"]) or {}
        given = _properties(exchange, dataset.allocation)
        for name in sorted(reg.STUDY_PROPERTIES):
            result = reg.compare_property(products, chemical, grade, name, given.get(name), exchange["unit"])
            if result is None:
                continue
            if result["status"] == "mismatch" and override.get("properties_reason"):
                result.update(status="overridden", reason=override["properties_reason"].strip())
            elif result["status"] == "mismatch":
                ref = f"{chemical}/{grade}" if grade else chemical
                report.warn(
                    f"{dataset.path} {exchange['key']}",
                    f"{name} {result['study']:.6g} kJ/kg differs from the registry's {result['registry']:.6g} kJ/kg of {ref} by more than "
                    f"{reg.STUDY_TOLERANCE:.0%} (give lci/mappings.yaml exchanges.{process.pid}/{exchange['key']}.properties_reason if intended)",
                )
            checks.append({"key": exchange["key"], "chemical": chemical, "grade": grade, **{k: _number(v) if isinstance(v, float) else v for k, v in result.items()}})
    return checks


def benchmark_results(processes: list[Process], benchmarks: bm.Registry | None, public: bool, report: Report) -> dict[str, list[dict]]:
    """Each dataset's KPIs (``benchmarks.evaluate``, with its allocation shares), by dataset path.
    In a library with a benchmark registry, these are warnings: a public process with fewer than
    ``benchmarks.MIN_KPIS`` KPIs (one that does not fail ``--strict``, ADR 0026), a process bound under a family its process.yaml does not list,
    and, outside ``--public``, a binding that names no dataset of the library."""
    if benchmarks is None:
        return {}
    results = {}
    for process in processes:
        for dataset in process.datasets:
            results[dataset.path], warnings = bm.evaluate(benchmarks, process.pid, dataset.data, dataset.shares)
            report.warnings.extend(warnings)
        ids = [d.data["id"] for d in process.datasets]
        for text in bm.family_mismatches(benchmarks, process.pid, ids, process.manifest.get("families") or []):
            report.warn(process.pid, text)
        count = bm.kpi_count(benchmarks, process.pid, ids)
        if is_public(process.manifest) and count < bm.MIN_KPIS:
            report.advise(  # a warning that does not fail --strict (ADR 0026)
                process.pid,
                f"{count} benchmarked KPI(s); a public process needs at least {bm.MIN_KPIS}, each with a source or a "
                "recorded no_open_reference (benchmarks/<family>.yaml, docs/benchmarks.md)",
            )
    if not public:
        for name in bm.unused_bindings(benchmarks, {(p.pid, d.data["id"]) for p in processes for d in p.datasets}):
            report.warn("benchmarks", f"datasets {name}: no such LCI dataset in the library (renamed?)")
    return results


#: The findings of core's ``lca.cutoff`` that are the cut-off criteria (docs/system-model.md
#: section 4). Its system-model findings (negative inputs, recyclables to energy recovery) are not
#: read here: the build checks the system model itself (``check_system_models``, the cut-off build's
#: refusal of credits).
CUTOFF_RULES = ("cheme.lca-cutoff-share", "cheme.lca-cutoff-sum", "cheme.lca-cutoff-never", "cheme.lca-cutoff-unchecked")


def cutoff_results(processes: list[Process], report: Report) -> dict[str, dict]:
    """The cut-off criteria (docs/system-model.md section 4) of each dataset that records cut
    flows (``cutoff:``), checked with core's ``lca.cutoff`` so that the build and
    ``cheme assess lca`` apply the same rule: each cut flow and all of them together below 1 % of
    the input mass, no never-cut flow. By dataset path, for ``datapackage.json``. A cut flow that
    fails core's schema is an error; a broken criterion is a warning (``--strict`` fails); a cut
    flow without an amount in kg is recorded, not warned (core's info). Without core installed the
    criteria are not checked: a warning."""
    cut = [(p, d) for p in processes for d in p.datasets if d.data.get("cutoff")]
    if not cut:
        return {}
    try:
        import chemeascode.domains.assessment.lca.cutoff as core_cutoff
        from chemeascode.domains.assessment.lca.schemas import CutoffFlow
        from pydantic import ValidationError
    except ImportError:
        for _, dataset in cut:
            report.warn(dataset.path, "cutoff: the cut-off criteria are not checked: they need core's chemeascode (lca.cutoff) installed")
        return {d.path: {"flows": sorted(f.get("key", "") for f in d.data["cutoff"] if isinstance(f, dict)), "checked": False, "findings": []} for _, d in cut}
    results = {}
    for _, dataset in cut:
        data = dataset.data
        flows, problems = [], []
        for number, flow in enumerate(data["cutoff"] if isinstance(data["cutoff"], list) else [data["cutoff"]]):
            try:
                flows.append(CutoffFlow.model_validate(flow))
            except ValidationError as failure:
                problems.extend(f"cutoff[{number}]{''.join(f'.{x}' for x in e['loc'])}: {e['msg']}" for e in failure.errors())
        if problems:
            report.error(dataset.path, "; ".join(problems))
            continue
        # the fields core's input mass reads (the treatment is for a system-model rule not read here)
        exchanges = [
            SimpleNamespace(
                key=e["key"], type=e["type"], amount=e["amount"], unit=e["unit"], phase=e.get("phase", "operation"), treatment=None,
                carrier=SimpleNamespace(kind=e["carrier"].get("kind")) if isinstance(e.get("carrier"), dict) else None,
            )
            for e in data["exchanges"]
        ]
        view = SimpleNamespace(system_model=data.get("system_model"), basis=data.get("basis", "1 h of operation"), exchanges=exchanges, cutoff=flows)
        found = [f for f in core_cutoff.findings(view, dataset.path) if f.rule in CUTOFF_RULES]
        for finding in found:
            if finding.level != "info":
                report.warn(dataset.path, f"cutoff: {finding.message} ({finding.rule}; {finding.hint})")
        results[dataset.path] = {
            "flows": sorted(f.key for f in flows),
            "checked": True,
            "input_mass_kg": _number(core_cutoff.input_mass(view)),
            "findings": [{"rule": f.rule, "level": f.level, "message": f.message} for f in found],
        }
    return results


def _factors_status(factors: dict | None) -> str:
    if not factors:
        return "none"
    if factors.get("example"):
        return "placeholder"
    statuses = {f.get("status") for f in factors.get("factors", [])}
    return "published" if statuses <= {"PUBLISHED", "EPD"} else "mixed"


def _data_status(dataset: dict) -> dict[str, int]:
    counts = {"given": 0, "calculated": 0, "assumed": 0}
    for exchange in dataset["exchanges"]:
        counts[exchange.get("provenance", "assumed")] = counts.get(exchange.get("provenance", "assumed"), 0) + 1
    return counts


def _functional_unit(study: dict | None) -> dict | None:
    fu = (study or {}).get("functional_unit")
    if not fu:
        return None
    return {"product": fu.get("product"), "amount": fu.get("amount", 1.0), "unit": fu.get("unit", "t")}


ALLOCATION_SOURCES = {
    "mappings": "the database's (lci/mappings.yaml allocation)",
    "study": "the study's (lca/lca.yaml)",
    "dataset": "the dataset's default",
    "default": "the default (mass)",
    "hierarchy": "the hierarchy's price-ratio rule, not the study's",
}


def _successor_text(successor: dict, key: str) -> str:
    """The successor of a deprecated activity: its activity code for the same product when the
    build has one, else the dataset id and version."""
    same = [code for code in successor["activities"] if code.endswith(f":{key}")]
    return same[0] if same else f"dataset {successor['id']} {successor['version']}" + ("" if successor["resolved"] else " (not in this build)")


def _comment(process: Process, dataset: Dataset, row: dict, skipped: list[str], excluded: list[str], model: str, commit: str | None, version: str, unlinked: list[str] | None = None, estimated: list[str] | None = None) -> str:
    method = dataset.allocation.get("method", "mass")
    share_text = ", ".join(f"{_name({'key': k})} {v * 100:.1f} %" for k, v in sorted(dataset.shares.items(), key=lambda kv: -kv[1]))
    lines = [
        f"ChemE-as-Code Process Atlas, process {process.pid}: {process.manifest['title']}.",
        f"Maturity: {process.manifest.get('maturity', 'unknown')}; review: {(process.manifest.get('validation') or {}).get('status', 'unknown')}. Screening-level data.",
        f"System model: {SYSTEM_MODELS[model]} ({METHODOLOGY_DOCUMENT}, methodology {METHODOLOGY_VERSION})."
        + ("" if model == "cutoff" else " A labelled variant, not the default cut-off database: it contains avoided-burden credits."),
        f"1 {row['unit']} of {row['reference product']}, from the unallocated LCI dataset {dataset.data['id']} ({dataset.path}, basis {dataset.data.get('basis', '1 h of operation')}).",
        f"Allocation: {method}, {ALLOCATION_SOURCES[dataset.allocation_source]}; hierarchy rule {dataset.rule}: {dataset.reason}; shares {share_text}. One single-output activity per co-product; the multi-output form is in the openLCA JSON-LD and Brightway multifunctional files of the build.",
        "Construction, maintenance, transport and end of life are technosphere inputs per unit of product, spread over the plant's life as in the dataset.",
        "Technosphere amounts are quantities of the linked reference product (a treatment activity is linked with the sign flipped by the installer).",
    ]
    if row.get("state"):
        lines.append(f"Product state: {row['state']}.")
    if dataset.successor:
        lines.append(f"DEPRECATED: superseded by {_successor_text(dataset.successor, row['key'])}. Kept so that existing links resolve; use the successor.")
    if skipped:
        lines.append("Not exported: " + "; ".join(skipped) + ".")
    if excluded:
        lines.append("Excluded by the cut-off system model (no credit): " + "; ".join(excluded) + ".")
    if unlinked:
        lines.insert(1, f"PRELIMINARY: {len(unlinked)} exchange(s) of this dataset have no mapping yet, so its LCI is incomplete; do not read a result from it as complete.")
        lines.append(
            "UNLINKED (mapping gaps of a preliminary LCI): " + "; ".join(unlinked)
            + ". These exchanges have no background link and count no burden; install() refuses the database until they are mapped."
        )
    if estimated:
        lines.insert(1, f"ESTIMATE: {len(estimated)} exchange(s) of this dataset link to an estimate proxy, so their supply chain is estimated from other products, not modelled (ADR 0039): " + "; ".join(estimated) + ".")
    if dataset.allocation.get("source"):
        lines.append(f"Allocation source: {' '.join(str(dataset.allocation['source']).split())}")
    lines.append(f"Atlas LCI {version}; library commit {commit or 'unknown'}.")
    return "\n".join(lines)


@dataclass
class Activity:
    row: dict
    comment: str
    metadata: dict
    exchanges: list[dict]


@dataclass
class Built:
    activities: list[Activity]
    proxies: list[Activity]
    markets: list[Activity]
    #: process id -> its activity rows
    by_process: dict[str, list[dict]]
    #: every market of markets/, exported or not, for datapackage.json
    market_entries: list[dict] = field(default_factory=list)
    #: every Atlas-to-Atlas link with its compatibility check
    links: list[dict] = field(default_factory=list)
    #: ADR 0052: the open background activities of the open variant (code open:<id>[:<location>])
    open_activities: list[Activity] = field(default_factory=list)


# --- estimate proxies (ADR 0039) -------------------------------------------------------------


def _library_product(library: Path | None, path: str, product: str) -> bool:
    """Whether the library has the dataset *path* with an exchange *product* (whether or not the
    build holds it: a public build leaves the unpublished processes out)."""
    if library is None or not (library / path).is_file():
        return False
    try:
        data = _yaml(library / path) or {}
    except yaml.YAMLError:
        return False
    return any(isinstance(e, dict) and e.get("key") == product and e.get("type") == "product" for e in data.get("exchanges") or [])


def check_estimate_proxies(linker: Linker, products: reg.Registry, library: Path | None) -> None:
    """Check every estimate proxy (one with a ``basis``) against the build's datasets: its
    ``chemical`` is a registry slug; each library product it names is an exported activity of the
    build, in kilogram on a mass or stoichiometric basis, and an input's ``content`` names a
    component the product's stated composition contains, with that fraction (a component it does
    not state, or a product without a composition, cannot be checked and is refused; the schema
    already refuses a content on a background ``use:`` input, which states no composition). A
    proxy that fails is refused (``linker.refused``): an error once an exchange would use it
    (``report_refused_proxies``), so a library holding part of the processes, whose exchanges never
    reach the proxy, still builds. A product of a process a public build leaves out makes the
    proxy unavailable in that build (``linker.unavailable``): an exchange mapped to it is a gap,
    never linked to a partial proxy. In both cases a library producer of the proxy's chemical, when
    the build holds one, is linked instead (it takes precedence over any proxy)."""
    for pid, proxy in sorted(linker.mappings["proxies"].items()):
        if not proxy.get("basis"):
            continue
        if proxy["chemical"] not in products.chemicals:
            linker.refused[pid] = f"chemical {proxy['chemical']!r} is not in the registry (chemicals/chemicals.yaml)"
            continue
        unknown = [c["chemical"] for c in proxy.get("coproducts") or [] if c["chemical"] not in products.chemicals]
        if unknown:
            linker.refused[pid] = f"co-product {', '.join(repr(c) for c in unknown)} is not in the registry (chemicals/chemicals.yaml)"
            continue
        for item in proxy["inputs"]:
            if "dataset" not in item:
                continue
            label = _input_label(item)
            ref = item["dataset"]
            provider = linker.by_dataset.get((ref["path"], ref["product"]))
            if provider is None:
                if _library_product(library, ref["path"], ref["product"]):
                    linker.unavailable.setdefault(pid, f"it names {label}, a product of a process this build does not hold (a public build holds public processes only)")
                else:
                    linker.refused[pid] = f"input {label} is not a product of this library: a proxy names an exported Atlas dataset's product (a missing product)"
                    break
                continue
            if proxy["basis"] != "non-mass" and provider["unit"] != "kilogram":
                linker.refused[pid] = f"input {label} is in {provider['unit']}, not kilogram: a {proxy['basis']} basis counts mass"
                break
            content = item.get("content")
            if not content:
                continue
            # the fraction is checked, never taken on trust (Linker.content_problem, shared with ADR 0043)
            problem = linker.content_problem(provider, ref["product"], content)
            if problem:
                linker.refused[pid] = f"input {label}: {problem}"
                break


def check_open_targets(linker: Linker, products: reg.Registry, library: Path | None, report: Report) -> None:
    """ADR 0052, in every build: each ``open: {atlas: <chemical>[/<grade>]}`` target names a
    chemical (and grade) of the registry; each ``open: {dataset: ...}`` target, and each
    ``dataset`` input of an open activity, names a product of a dataset of the library, and the
    ``chemical`` of an ``open: {io: ...}`` target (ADR 0062) one of the registry. A name is
    also known when the kit's own library has it: a partial library (the tests') builds with the
    kit's mappings, or a copy of them, and a registry and processes of its own. A target the
    build does not hold (a public build leaves the unpublished processes out, a partial library
    holds a few) is a gap of the open variant (``open_chain``), not an error."""
    kit = _base_dir("lci").parent
    kit_products: list[reg.Registry] = []

    def known(chemical: str, grade: str) -> bool:
        for registry in (products, *kit_products):
            if chemical in registry.chemicals and (not grade or (chemical, grade) in registry.grades):
                return True
        if not kit_products and (kit / "chemicals" / "chemicals.yaml").is_file():
            kit_products.append(reg.load(_yaml(kit / "chemicals" / "chemicals.yaml") or {}))
            return known(chemical, grade)
        return False

    def product(ref: dict) -> str | None:
        key = (ref["path"], ref["product"])
        if key in linker.by_dataset or _library_product(library, *key) or _library_product(kit, *key):
            return None
        return f"{ref['path']}#{ref['product']} is not a product of a dataset of this library"

    for tid, entry in sorted(linker.mappings["technosphere"].items()):
        target = entry.get("open")
        if not target:
            continue
        where = f"lci/mappings.yaml technosphere.{tid}.open"
        if "atlas" in target:
            chemical, _, grade = target["atlas"].partition("/")
            if not known(chemical, ""):
                report.error(where, f"atlas: {chemical!r} is not a chemical of chemicals/chemicals.yaml")
            elif not known(chemical, grade):
                report.error(where, f"atlas: {chemical}/{grade}: {grade!r} is not a grade of {chemical} (chemicals/chemicals.yaml)")
        elif "dataset" in target:
            problem = product(target["dataset"])
            if problem:
                report.error(where, f"dataset: {problem}")
        elif target.get("chemical") and not known(target["chemical"], ""):
            report.error(where, f"chemical: {target['chemical']!r} is not a chemical of chemicals/chemicals.yaml (ADR 0062)")
    for oid, versions in sorted(linker.open_activities.items()):
        for version in versions:
            for item in version.get("inputs") or []:
                problem = "dataset" in item and product(item["dataset"])
                if problem:
                    report.error(f"lci/{version['_file']}: {oid} ({version['location']})", f"input {problem}")


def report_refused_proxies(linker: Linker, report: Report) -> None:
    """The refused estimate proxies an exchange was mapped to, as errors (once each)."""
    for pid in sorted(linker.attempted):
        report.error(f"lci mappings: proxies.{pid}", linker.refused[pid])


def _supersede_proxy(entry: dict, db_name: str) -> None:
    """A library producer of the chemical an estimate proxy stands for takes precedence (ADR 0039):
    the Atlas activity ``link_atlas`` named becomes the exchange's own link, inside the Atlas, in
    place of the proxy (the market of its grade, else the plant)."""
    entry.update({
        "name": entry.pop("atlas activity"), "reference product": entry.pop("atlas reference product"), "location": entry.pop("atlas location"),
        "database": db_name, "atlas location rule": "fixed",
    })
    for key in [k for k in entry if k.startswith("atlas plant ")]:
        del entry[key]


def _estimate(exchange: dict, pid: str, proxy: dict) -> tuple[dict, str]:
    """The exchange as an estimate proxy's input scores it (ADR 0039): its further technological
    correlation (the fifth pedigree score, the TfS TeR) raised to ``ESTIMATE_TECHNOLOGY_SCORE``,
    and the ``atlas estimate`` text that says so."""
    pedigree = exchange.get("pedigree") or {}
    scores = list(pedigree.get("scores") or [])
    head = f"ESTIMATE (ADR 0039): linked to proxy:{pid}, {proxy['name']}, which stands for {proxy['chemical']} on a {proxy['basis']} basis; its supply chain is estimated, not modelled"
    if proxy.get("coproducts"):
        allocation, _ = proxy_allocation(proxy)
        if allocation:
            head += f"; its route's co-products take {1 - allocation['share']:.4g} of the inputs by {allocation['method']} allocation (ADR 0050)"
    if len(scores) != 5:
        return exchange, f"{head}; the exchange has no pedigree to penalise"
    raised = [*scores[:4], max(scores[4], ESTIMATE_TECHNOLOGY_SCORE)]
    scored = {**exchange, "pedigree": {**pedigree, "scores": raised}}
    return scored, f"{head}; pedigree technological correlation {scores[4]} -> {raised[4]}"


def circular_proxies(activities: list[Activity], proxies: list[Activity], markets: list[Activity], report: Report) -> None:
    """Refuse an estimate proxy whose inputs reach back to it (ADR 0039): through the library
    products it names, their datasets' links inside the Atlas (pinned, market, plant, a market's
    suppliers) and the exchanges linked to proxies, to an activity that consumes the proxy. A
    proxy that rests on a product made with itself is circular."""
    edges: dict[str, set[str]] = {}
    for activity in [*activities, *proxies, *markets]:
        targets = edges.setdefault(activity.row["code"], set())
        for exchange in activity.exchanges[1:]:
            for key in ("atlas code", "atlas plant code"):
                if exchange.get(key):
                    targets.add(exchange[key])
            if exchange.get("atlas proxy"):
                targets.add(f"proxy:{exchange['atlas proxy']}")
    for proxy in proxies:
        if not proxy.metadata.get("atlas estimate"):
            continue
        start = proxy.row["code"]
        stack: list[tuple[str, list[str]]] = [(start, [start])]
        seen: set[str] = set()
        while stack:
            node, path = stack.pop()
            for nxt in sorted(edges.get(node, ())):
                if nxt == start:
                    report.error(f"lci mappings: proxies.{start.removeprefix('proxy:')}", "circular link: " + " -> ".join([*path, start]) + ": an estimate proxy cannot rest on a product made with itself")
                    stack = []
                    break
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append((nxt, [*path, nxt]))


def _rated(exchange: dict) -> bool:
    """An exchange core's data quality rating reads (core ``lca.quality._counted``) with a pedigree."""
    source = str(exchange.get("source") or "")
    released = (exchange["type"] == "output" and source.startswith(RELEASED)) or (exchange["type"] == "input" and source.startswith(TAKEN))
    return exchange["type"] != "product" and not exchange.get("free") and not released and len((exchange.get("pedigree") or {}).get("scores") or []) == 5


def penalised_rating(dataset: Dataset, penalties: dict[str, tuple[list[int] | None, list[int] | None]]) -> dict | None:
    """The dataset's data quality rating (``lca/manifest.json``, core's TfS DQR) with the
    estimate penalty of its exchanges linked to an estimate proxy (ADR 0039). An unweighted
    rating is recomputed as core does (the mean of the rated exchanges' pedigree scores: TeR,
    GeR, TiR, P, C), with the penalised technological scores, when the unpenalised recomputation
    reproduces the manifest's; otherwise (a weighted rating, or one that does not reproduce) the
    rating is kept and ``proxy_penalty`` says it was not recomputed. Without a rating, only the
    penalty is recorded."""
    keys = sorted(penalties)
    rule = f"exchanges linked to an estimate proxy: further technological correlation (TeR) at least {ESTIMATE_TECHNOLOGY_SCORE} (ADR 0039)"
    rating = dataset.data_quality
    if not rating:
        return {"proxy_penalty": {"exchanges": keys, "rule": rule, "recomputed": False, "reason": "the dataset has no data quality rating (lca/manifest.json)"}}
    rated = [e for e in dataset.data["exchanges"] if _rated(e)]

    def means(changed: bool) -> list[float]:
        rows = [(penalties[e["key"]][1] if changed and e["key"] in penalties and penalties[e["key"]][1] else e["pedigree"]["scores"]) for e in rated]
        return [sum(r[i] for r in rows) / len(rows) for i in range(5)]

    kept = {**rating, "proxy_penalty": {"exchanges": keys, "rule": rule, "recomputed": False}}
    if rating.get("weighted") or not rated or rating.get("exchanges") != len(rated):
        kept["proxy_penalty"]["reason"] = "a weighted rating, or one this build cannot reproduce from the dataset's pedigrees: the exported pedigrees carry the penalty"
        return kept
    reliability, completeness, temporal, geo, tech = means(False)
    if any(abs(a - float(rating.get(k, -99))) > 1e-3 for a, k in ((tech, "TeR"), (geo, "GeR"), (temporal, "TiR"), (reliability, "P"), (completeness, "C"))):
        kept["proxy_penalty"]["reason"] = "the dataset's pedigrees do not reproduce the manifest's rating: the exported pedigrees carry the penalty"
        return kept
    reliability, completeness, temporal, geo, tech = means(True)
    indicators = {"TeR": tech, "GeR": geo, "TiR": temporal}
    before = {k: rating.get(k) for k in ("TeR", "dqr", "dqr_pef", "weakest")}
    return {
        **rating,
        "TeR": round(tech, 4),
        "dqr": round((tech + geo + temporal) / 3, 4),
        "dqr_pef": round((tech + geo + temporal + reliability) / 4, 4),
        "weakest": max(indicators, key=lambda k: (indicators[k], -list(indicators).index(k))),
        "proxy_penalty": {"exchanges": keys, "rule": rule, "recomputed": True, "before": before},
    }


#: Energy carriers a plant may export beside its products (ADR 0059): such a co-product is not an
#: Atlas producer of the commodity a consumer buys (the site's grid, its steam supply).
ENERGY_PRODUCTS = ("electricity", "steam")


def exported_energy(process: Process, dataset: Dataset) -> set[str]:
    """The product keys of *dataset* that are exported energy: electricity or steam made beside a
    product of another kind (a steel works' process-gas power, a reformer's export steam). Such a
    product is never the automatic Atlas alternative of an input (``prefer_atlas``), so grid
    electricity follows the site; a consumer that takes it on an integrated site pins it
    (``link.dataset``). A plant whose only products are energy (a utility boiler) is a producer."""
    products = [e["key"] for e in dataset.data["exchanges"] if e["type"] == "product"]
    energy = {key for key in products if flow_chemical(process, design_case(dataset), key)[0] in ENERGY_PRODUCTS}
    return energy if len(energy) < len(products) else set()


def build_activities(processes: list[Process], mappings: dict, products: reg.Registry, db_name: str, commit: str | None, version: str, report: Report, model: str = "cutoff", excluded_log: list[dict] | None = None, markets: list[mk.Market] | None = None, public: bool = False, library: Path | None = None, background: str | None = None, open_activities: dict[str, list[dict]] | None = None, open_site: set[str] | None = None, hierarchy: rg.Hierarchy | None = None) -> Built:
    """*mappings* is the profile of *model* (``profile()``); every exchange the cut-off model
    excludes is appended to *excluded_log*. *library* tells a library product an estimate proxy
    names that a public build does not hold from one the library does not have (ADR 0039).
    *background* ``open`` builds the open variant (ADR 0052) from *open_activities* (by id) and
    the ids that follow the site, *open_site*. *hierarchy* is the region tree every regional
    fallback walks (ADR 0059; default lci/regions.yaml)."""
    utilities = {slug for slug, entry in products.chemicals.items() if entry.get("kind") == "utility"}
    linker = Linker(mappings, db_name, set(products.chemicals), utilities=utilities, model=model, markets=list(markets or []),
                    hierarchy=hierarchy or rg.default(), background=background, open_activities=dict(open_activities or {}), open_site=set(open_site or ()))
    excluded_log = [] if excluded_log is None else excluded_log
    links: list[dict] = []
    rows_by_process: dict[str, list[tuple[Dataset, dict]]] = {}
    for process in processes:
        for dataset in process.datasets:
            exported = exported_energy(process, dataset)
            for row in _product_rows(process, dataset, products):
                rows_by_process.setdefault(process.pid, []).append((dataset, row))
                linker.by_dataset[(dataset.path, row["key"])] = row
                if row["key"] in exported:
                    row["exported_energy"] = True  # never an automatic Atlas producer of the grid commodity
                if (mappings["exchanges"].get(f"{process.pid}/{row['key']}") or {}).get("atlas") is False:
                    row["not_producer"] = True  # a distribution step (ADR 0068): re-delivers a product it did not make
                if row["chemical"]:
                    linker.producers.setdefault(row["chemical"], []).append((process.pid, row))
    for producers in linker.producers.values():
        producers.sort(key=lambda p: (p[0], p[1]["code"]))
    identities: dict[tuple, str] = {}
    for rows in rows_by_process.values():
        for dataset, row in rows:
            identity = (row["name"], row["reference product"], row["location"], row["unit"])
            if identity in identities:
                report.error(
                    dataset.path,
                    f"{row['code']} has the name, reference product, location and unit of {identities[identity]}: "
                    "the installer cannot tell them apart (a second dataset of one process for the same product needs its own "
                    "location, or must be a design case's dataset written by cheme assess lca --write --case, whose activity "
                    "name carries the case: ADR 0034)",
                )
            identities[identity] = row["code"]
            linker.datasets[row["code"]] = dataset
            linker.rows[row["code"]] = row
    # the proxies first: a market's route may stand on an estimate proxy (ADR 0047)
    check_estimate_proxies(linker, products, library)
    market_activities, market_entries = build_markets(linker, products, db_name, commit, version, report, public, links)
    check_open_targets(linker, products, library, report)
    # ADR 0052: an open background activity is told apart from the datasets and markets as they are from each other
    for code, market_row in sorted(linker.market_rows.items()):
        identities.setdefault((market_row["name"], market_row["reference product"], market_row["location"], market_row["unit"]), code)
    for oid, versions in sorted(linker.open_activities.items()):
        for activity in versions:
            identity = (activity["name"], activity["reference_product"], activity["location"], activity["unit"])
            if identity in identities:
                report.error(f"lci/{activity['_file']}", f"{oid} ({activity['location']}) has the name, reference product, location and unit of {identities[identity]}: the installer cannot tell them apart")
    #: dataset path -> {exchange key: (pedigree scores, as penalised)} of its estimated exchanges
    penalties: dict[str, dict[str, tuple[list[int] | None, list[int] | None]]] = {}

    activities: list[Activity] = []
    for process in processes:
        for dataset, row in rows_by_process.get(process.pid, []):
            per_unit = dataset.shares[row["key"]] / row["amount"] if row["amount"] > 0 else None
            if per_unit is None:
                report.error(dataset.path, f"{row['key']} has no amount")
                continue
            exchanges = [
                {
                    "name": row["name"],
                    "amount": 1.0,
                    "unit": row["unit"],
                    "type": "production",
                    "database": db_name,
                    "reference product": row["reference product"],
                    "location": row["location"],
                    "atlas key": row["key"],
                }
            ]
            skipped: list[str] = []
            excluded: list[str] = []
            unlinked: list[str] = []
            estimated: list[str] = []
            for exchange in dataset.data["exchanges"]:
                if exchange["type"] == "product":
                    continue
                try:
                    kind, target = linker.resolve(process, dataset, exchange)
                except OpenGap as failure:
                    # ADR 0052: exported unlinked below, as a gap of link open (counted apart from the mapping gaps)
                    kind, target = "technosphere", {"name": _name(exchange), "unit": BW_UNITS[exchange["unit"]], "_open_gap": failure}
                except GapError as failure:
                    reason = str(failure).removeprefix(f"{dataset.path} {exchange['key']}: ")
                    if failure.unmapped and float(exchange["amount"]) == 0.0 and exchange.get("provenance") in DECLARED_ZERO_PROVENANCE and not _unestimated(exchange):
                        # ADR 0053: a declared zero is a known zero, not a missing contribution: not a gap, not
                        # exported (it would carry no amount), listed as an advisory. A zero assumed or estimated
                        # may be a placeholder (lime-1's refractory lining: "no amount sourced") and stays a gap
                        what = "flow identity" if failure.link == "biosphere" else f"{failure.link} mapping"
                        entry = {"process": process.pid, "path": dataset.path, "key": exchange["key"], "link": failure.link}
                        if entry not in report.declared_zeros:  # once per exchange, not per co-product
                            report.declared_zeros.append(entry)
                            report.advise(f"{process.pid}: {dataset.path} {exchange['key']}", f"declared zero, no {what}: not exported, not a gap (ADR 0053)")
                        skipped.append(f"{exchange['key']} (declared zero, no {what})")
                        continue
                    # a gap of a preliminary LCI, public or not (ADR 0026): exported unlinked (no database, no guess), never dropped
                    report.gap(process.pid, dataset, exchange, failure.link, reason)
                    unlinked.append(f"{exchange['key']} ({reason})")
                    kind = "biosphere" if failure.link == "biosphere" else "technosphere"
                    target = {"name": _name(exchange), "unit": BW_UNITS[exchange["unit"]], "atlas gap": f"unlinked, no {failure.link} mapping: {reason}"}
                except BuildError as failure:
                    if str(failure) not in report.errors:  # once per exchange, not per co-product
                        report.errors.append(str(failure))
                    continue
                if kind == "skip":
                    skipped.append(str(target))
                    continue
                if kind == "excluded":
                    excluded.append(f"{exchange['key']} ({target})")
                    entry = {"process": process.pid, "dataset": dataset.data["id"], "key": exchange["key"], "decision": target}
                    if entry not in excluded_log:
                        excluded_log.append(entry)
                    continue
                # ADR 0055: the further flows of an entry that splits the exchange, exported beside it below
                more = target.pop("_more", [])
                # a biosphere flow's list unit, or an override's content (ADR 0043): kg of the linked product per kg counted
                unallocated = float(exchange["amount"]) * target.pop("amount factor", 1.0)
                amount = _number(unallocated * per_unit)
                gap = "atlas gap" in target
                if model == "cutoff" and kind == "technosphere" and amount < 0 and not gap:
                    refusal = (
                        f"{dataset.path} {exchange['key']}: negative technosphere amount: an avoided burden (credit), which a "
                        "cut-off build refuses; list the flow in lci/mappings.yaml cutoff_exclusions, or build the substitution variant"
                    )
                    if refusal not in report.errors:  # once per exchange, not per co-product
                        report.errors.append(refusal)
                    continue
                estimate = target.pop("_estimate", None) if kind == "technosphere" else None
                open_gap = target.pop("_open_gap", None)
                entry = {"amount": amount, "type": kind, "atlas key": exchange["key"], **target}
                entry["_unallocated"] = _number(unallocated)  # per basis, for the multi-output formats (not a workbook column)
                scored = exchange
                if target.get("atlas link") != "pinned" and _pin_fixed(mappings, process, exchange):
                    problem = f"{process.pid}: {exchange['key']}: regional.fixed keeps a pin in every region (ADR 0059), but the exchange is not pinned (link.dataset)"
                    if problem not in report.errors:
                        report.errors.append(problem)
                if gap:
                    pass  # unlinked: no categories, no provider, no Atlas alternative
                elif kind == "biosphere":
                    entry["categories"] = "::".join(target["categories"])
                elif target.get("atlas link") == "pinned":
                    # an exchange linked explicitly (link.dataset) has chosen its producer (its carrier was
                    # checked in resolve); one mapped to a proxy may still prefer an Atlas producer
                    provider = linker.rows[target["atlas code"]]
                    chemical = _chemical(process, exchange, mappings, linker.registry)
                    check = linker.check(chemical, process.grades.get(exchange["key"]), provider, "pinned", exchange.get("carrier"))
                    entry["atlas check"] = check["text"]
                    # ADR 0059: in an install for a region a pinned input yields to the market of its
                    # product on the consumer's region chain, unless its override keeps it (regional.fixed)
                    markets, fallback = linker.regional_markets(chemical or provider.get("chemical") or "", process.grades.get(exchange["key"]) or provider.get("grade"), provider["unit"], process.pid)
                    _regional_fields(entry, markets, fallback)
                    fixed = _pin_fixed(mappings, process, exchange)
                    if fixed:
                        entry["atlas pin fixed"] = fixed
                    links.append({**_link(row, exchange, provider, "pinned", check), "region": {"requested": row["location"], "used": None, "fallback": None, "markets": markets, "fixed": fixed}})
                elif estimate:
                    # ADR 0039: a library producer of the chemical the proxy stands for takes precedence
                    proxy = mappings["proxies"][estimate]
                    # the links and warnings of the trial count only when the exchange is not a gap
                    found: list[dict] = []
                    trial = Report()
                    link_atlas(linker, process, exchange, row, entry, target, trial, found, chemical=proxy["chemical"])
                    problem = linker.refused.get(estimate) or linker.unavailable.get(estimate)
                    if entry.get("atlas activity") or not problem:
                        links.extend(found)
                        report.warnings.extend(w for w in trial.warnings if w not in report.warnings)
                    if entry.get("atlas activity"):
                        _supersede_proxy(entry, db_name)
                        state = f" (it is also {'refused' if estimate in linker.refused else 'unavailable in this build'}: {problem})" if problem else ""
                        message = f"the estimate proxy {estimate!r} is not used: {entry['atlas code']} makes {proxy['chemical']} and is linked instead (ADR 0039){state}; remove the proxy from the mappings"
                        if f"{process.pid}: {exchange['key']}: {message}" not in report.warnings:
                            report.advise(f"{process.pid}: {exchange['key']}", message)
                    elif problem:
                        # no producer, and a proxy this build cannot use: a gap (ADR 0026), never a partial proxy
                        if estimate in linker.refused:
                            linker.attempted.add(estimate)
                            reason = f"mapped to the estimate proxy {estimate!r}, which is refused: {problem}"
                        else:
                            reason = f"mapped to the estimate proxy {estimate!r}, which this build cannot use: {problem}"
                        report.gap(process.pid, dataset, exchange, "technosphere", reason)
                        unlinked.append(f"{exchange['key']} ({reason})")
                        entry = {"amount": amount, "type": kind, "atlas key": exchange["key"], "name": _name(exchange), "unit": BW_UNITS[exchange["unit"]],
                                 "atlas gap": f"unlinked, no technosphere mapping: {reason}", "_unallocated": entry["_unallocated"]}
                    else:
                        linker.proxies_used.add(estimate)
                        scored, text = _estimate(exchange, estimate, proxy)
                        entry.update({"atlas proxy": estimate, "atlas estimate": text})
                        estimated.append(f"{exchange['key']} (proxy:{estimate})")
                        report.estimate(process.pid, dataset, exchange, estimate, proxy)
                        penalties.setdefault(dataset.path, {})[exchange["key"]] = (
                            list((exchange.get("pedigree") or {}).get("scores") or []) or None,
                            list((scored.get("pedigree") or {}).get("scores") or []) or None,
                        )
                elif background != "open":
                    link_atlas(linker, process, exchange, row, entry, target, report, links)
                else:
                    # ADR 0052: the open variant links an entry to its explicit open target only, never to an Atlas
                    # producer picked automatically (prefer_atlas would take any plant that exports the product, e.g. a
                    # steel works' surplus electricity for every consumer of grid power); no install-time alternative
                    if open_gap is not None:
                        reason = str(open_gap).removeprefix(f"{dataset.path} {exchange['key']}: ")
                        before = len(report.gaps)
                        report.gap(process.pid, dataset, exchange, "open", reason)
                        if len(report.gaps) > before:  # once per exchange, not per co-product
                            report.missing_open(open_gap)
                        unlinked.append(f"{exchange['key']} ({reason})")
                        entry = {"amount": amount, "type": kind, "atlas key": exchange["key"], "name": _name(exchange), "unit": BW_UNITS[exchange["unit"]],
                                 "atlas gap": f"unlinked, {reason}", "_unallocated": entry["_unallocated"]}
                entry.update(_uncertainty(scored, amount))
                kind_of = (exchange.get("uncertainty") or {}).get("distribution", "lognormal")
                if kind_of != "lognormal":
                    report.warn(f"{dataset.path} {exchange['key']}", f"uncertainty distribution {kind_of!r} (and the pedigree) is not exported: Brightway sees this exchange as deterministic")
                entry.update(_pedigree_column(scored))
                carrier = _carrier_text(exchange.get("carrier"))
                if carrier:
                    entry["atlas carrier"] = carrier
                if exchange.get("title"):
                    entry["comment"] = exchange["title"]
                exchanges.append(entry)
                for part in more:
                    # ADR 0055: one exchange per further flow of the split, with the same key, pedigree and spread
                    part_unallocated = float(exchange["amount"]) * part.pop("amount factor")
                    part_amount = _number(part_unallocated * per_unit)
                    extra = {k: v for k, v in entry.items() if k not in ("uncertainty type", "loc", "scale", "negative", "atlas flow uuid")}
                    extra.update(part)
                    extra.update({"amount": part_amount, "_unallocated": _number(part_unallocated), "categories": "::".join(part["categories"])})
                    extra.update(_uncertainty(scored, part_amount))
                    exchanges.append(extra)
            comment = _comment(process, dataset, row, skipped, excluded, model, commit, version, unlinked, estimated)
            metadata = {
                "code": row["code"],
                "reference product": row["reference product"],
                "unit": row["unit"],
                "location": row["location"],
                "type": "process",
                "production amount": 1,
                "comment": comment,
                "atlas process": process.pid,
                "atlas dataset": dataset.data["id"],
                "atlas maturity": process.manifest.get("maturity", ""),
                "atlas allocation": dataset.allocation.get("method", "mass"),
                "atlas system model": model,
                "atlas methodology version": METHODOLOGY_VERSION,
            }
            if row.get("state"):
                metadata["atlas product state"] = row["state"]
            if row.get("carrier"):
                metadata["atlas carrier"] = _carrier_text(row["carrier"])
            if dataset.successor:
                metadata["atlas superseded by"] = _successor_text(dataset.successor, row["key"])
            if unlinked:
                metadata["atlas gaps"] = len(unlinked)
                metadata["atlas preliminary"] = True
            if estimated:
                metadata["atlas estimates"] = len(estimated)
            activities.append(Activity(row, comment, metadata, exchanges))

    open_built: list[Activity] = []
    if background == "open":
        try:
            for where, problem, fatal in open_standalone(linker):
                (report.errors.append(f"{where}: {problem}") if fatal else report.advise(where, problem))
            open_closure(linker)
            open_built = open_background_activities(linker, version, commit)
        except BuildError as failure:
            report.errors.append(str(failure))
        for tid, used in sorted(linker.open_fallbacks.items()):
            report.advise(f"lci/mappings.yaml technosphere.{tid}.open", f"open:{used.split()[0]} has no version at the default site location {mappings['default_site_location']}: its fallback {used} is linked (ADR 0052)")
    proxies: list[Activity] = []
    for pid in sorted(linker.proxies_used):
        proxy = mappings["proxies"][pid]
        row = {"code": f"proxy:{pid}", "name": proxy["name"], "reference product": proxy["reference_product"], "unit": proxy["unit"], "location": proxy["location"]}
        if proxy.get("chemical"):
            row.update({"chemical": proxy["chemical"], "grade": None})
        exchanges = [{"name": row["name"], "amount": 1.0, "unit": row["unit"], "type": "production", "database": db_name, "reference product": row["reference product"], "location": row["location"]}]
        # ADR 0050: a route with co-products gives the proxy its allocated share of every input
        allocation, _ = proxy_allocation(proxy)
        share = allocation["share"] if allocation else 1.0
        if allocation:
            row["allocation"] = {k: allocation[k] for k in ("method", "share", "shares", "outputs", "follows_hierarchy")}
            ratio = allocation["ratio"]
            row["allocation"]["price_ratio"] = None if ratio is None else (round(ratio, 4) if math.isfinite(ratio) else "unbounded")
        for item in proxy["inputs"]:
            if model == "cutoff" and item["amount"] < 0:  # load_mappings refuses it already
                report.error(f"proxies.{pid}", f"negative input of {_input_label(item)}: an avoided-burden credit in a cut-off build")
            comment = item["source"] + (f" (counted as its {item['content']['component']}, mass fraction {item['content']['fraction']:g})" if item.get("content") else "")
            if allocation:
                comment += f" [the route's {item['amount']:g} x {share:.6g}, {allocation['method']} allocation, ADR 0050]"
            if "dataset" in item:
                # a library product (ADR 0039), linked inside the Atlas as link.dataset is
                provider = linker.by_dataset[(item["dataset"]["path"], item["dataset"]["product"])]
                check = linker.check(provider.get("chemical"), None, provider, "pinned")
                target = {**linker._own(provider), "atlas location rule": "fixed", "atlas code": provider["code"], "atlas link": "proxy", "atlas check": check["text"]}
                key = f"proxy:{provider['code']}"
                links.append(_link(row, key, provider, "proxy", check))
            else:
                target = linker.technosphere(item["use"], mappings["technosphere"][item["use"]]["activity"]["unit"], f"proxies.{pid}")
                key = f"proxy:{item['use']}"
            factor = 1.0
            if background == "open":  # ADR 0052: an open target may count a content, or be an estimate proxy
                factor = target.pop("amount factor", 1.0)
                if target.get("_estimate"):
                    target["atlas proxy"] = target.pop("_estimate")
            exchanges.append({"amount": _number(item["amount"] * share * factor), "type": "technosphere", "atlas key": key, "comment": comment, **target})
        for item in proxy.get("emissions") or []:  # ADR 0056: elementary flows by their biosphere3 identity
            flow = item["flow"]
            exchanges.append({
                "amount": _number(item["amount"]), "type": "biosphere", "name": flow["name"], "categories": "::".join(flow["categories"]), "unit": flow["unit"],
                "atlas key": f"emission:{flow['name']}", "atlas flow uuid": flow["uuid"], "comment": " ".join(item["source"].split()),
            })
        inputs = "Inputs" + (" of the whole route, before allocation" if allocation else "") + ": " + ("; ".join(f"{_input_label(i)} {i['amount']:g}: {i['source']}" for i in proxy["inputs"]) or "none")
        if proxy.get("emissions"):
            inputs += "\nEmissions: " + "; ".join(f"{i['flow']['name']} ({'::'.join(i['flow']['categories'])}) {i['amount']:g} {i['flow']['unit']}: {' '.join(i['source'].split())}" for i in proxy["emissions"])
        if proxy.get("basis"):
            stated = {"stoichiometric": f"stoichiometric basis ({proxy.get('reaction', '')}, mass conserved)", "mass": "mass basis (mass conserved)", "non-mass": f"non-mass basis ({proxy.get('basis_reason', '')})"}[proxy["basis"]]
            kind = (
                f"Atlas estimate proxy (lci/mappings.yaml, ADR 0039): stands for {proxy['chemical']}, which no library process in this build makes, "
                f"by other products on a {stated}. An ESTIMATE: every exchange linked to it is marked (atlas estimate) and its technological pedigree raised."
            )
            if allocation:
                kind += f" Its route has co-products (ADR 0050), {allocation['text']}; the inputs below are scaled by that share."
        elif proxy.get("emissions"):
            kind = "Atlas emission proxy (lci/mappings.yaml, ADR 0056): the elementary flows of a combustion or release that a dataset books as a technosphere exchange, per unit of it."
        else:
            kind = "Atlas screening proxy (lci/mappings.yaml): stands in where datasets count a flow in a unit the background has no activity for."
        comment = "\n".join([kind, f"{' '.join(proxy['source'].split())}", inputs, f"Atlas LCI {version}; library commit {commit or 'unknown'}."])
        metadata = {"code": row["code"], "reference product": row["reference product"], "unit": row["unit"], "location": row["location"], "type": "process", "production amount": 1, "comment": comment, "atlas proxy": pid}
        if proxy.get("basis"):
            metadata.update({"atlas estimate": True, "atlas chemical": proxy["chemical"], "atlas basis": proxy["basis"]})
        if allocation:
            metadata.update({
                "atlas allocation": allocation["method"], "atlas allocation share": _number(share),
                "atlas coproducts": "; ".join(f"{slug} {mass:g} kg/kg" for slug, mass in allocation["outputs"].items() if slug != proxy["chemical"]),
            })
        proxies.append(Activity(row, comment, metadata, exchanges))
    report_refused_proxies(linker, report)
    circular_proxies(activities, proxies, market_activities, report)
    for process in processes:
        for dataset in process.datasets:
            if dataset.path in penalties:
                dataset.data_quality = penalised_rating(dataset, penalties[dataset.path])

    by_process = {pid: [r for _, r in rows] for pid, rows in rows_by_process.items()}
    return Built(activities, proxies, market_activities, by_process, market_entries, links, open_built)


def _open_input_target(linker: Linker, item: dict, where: str) -> dict:
    """An open activity's or a proxy's input resolved under the open profile (ADR 0052): a
    technosphere entry by ``use``, or an Atlas product by ``dataset`` (with ``amount factor``
    for a ``content``)."""
    if "use" in item:
        entry = linker.mappings["technosphere"][item["use"]]
        try:
            target = linker.technosphere(item["use"], _entry_unit(entry, linker.mappings["proxies"]), where)
        except OpenGap as failure:
            # only what open_chain found complete is exported: an exported activity with a gap is a builder fault
            raise BuildError(f"{failure} (an exported proxy or open activity reached an input without an open target: a fault of build_lci.py, ADR 0052)") from None
        if target.get("_estimate"):
            linker.proxies_used.add(target["_estimate"])
        return target
    ref = item["dataset"]
    row = linker.by_dataset[(ref["path"], ref["product"])]
    check = linker.check(row.get("chemical"), row.get("grade"), row, "pinned")
    target = {**linker._own(row), "atlas location rule": "fixed", "atlas code": row["code"], "atlas link": "open", "atlas check": check["text"]}
    if item.get("content"):
        problem = linker.content_problem(row, ref["product"], item["content"])
        if problem or row["unit"] != "kilogram":
            raise BuildError(f"{where}: input {_input_label(item)}: {problem or 'a content scales kilogram only'} (ADR 0043)")
        target["amount factor"] = 1.0 / item["content"]["fraction"]
    return target


def _at_own_location(linker: Linker, target: dict, location: str) -> None:
    """Point a site input of an open activity's version at *location* to that location's version
    (ADR 0085): the grid of US-ERCT burns the gas of US-ERCT, not of the default site. Up the
    hierarchy, then the entry's fallback, as the installer's ``_site_version`` does; an install
    with a location still moves every site input there (ADR 0059)."""
    fallback = target.get("atlas open fallback")
    if not fallback:
        return
    oid = target["atlas code"].split(":")[1]
    chosen, _ = rg.resolve({a["location"] for a in linker.open_activities[oid]}, location, linker.hierarchy, fallback, last=None)
    target.update({"location": chosen, "atlas code": f"open:{oid}:{chosen}"})


def open_standalone(linker: Linker) -> list[tuple[str, str, bool]]:
    """ADR 0063: every activity of lci/open is exported in the open variant, also one that no
    exchange of the build reaches (a standalone screening product of #1811, published for studies
    outside the Atlas chains), when its inputs resolve under the open profile. Marks each such
    activity used and returns the problems as (where, text, fatal): an activity that no technosphere
    entry names and whose inputs have no open target is an error (a published dataset may not have a
    gap); one that an entry names is left out with an advisory (its consumers, if any, are gaps)."""
    named = {e["open"]["activity"] for e in linker.mappings["technosphere"].values() if (e.get("open") or {}).get("activity")}
    problems: list[tuple[str, str, bool]] = []
    for oid in sorted(set(linker.open_activities) - linker.open_used):
        versions = linker.open_activities[oid]
        inputs = [item for version in versions for item in version.get("inputs") or []]
        problem, _, _ = linker._open_inputs(inputs, f"open:{oid}", {})
        if problem is None:
            linker.open_used.add(oid)
            continue
        where = f"{versions[0]['_file']} {oid}"
        if oid in named:
            problems.append((where, f"not exported: an input has no open target ({problem}) (ADR 0063)", False))
        else:
            problems.append((where, f"a standalone open activity has an input without an open target ({problem}): it cannot be published (ADR 0063)", True))
    return problems


def open_closure(linker: Linker) -> None:
    """Mark every proxy and open activity the exported ones reach through their inputs (ADR
    0052), until nothing is added: each is exported once, whatever links it."""
    while True:
        size = (len(linker.proxies_used), len(linker.open_used))
        for pid in sorted(linker.proxies_used):
            for item in linker.mappings["proxies"][pid]["inputs"]:
                if "use" in item:
                    _open_input_target(linker, item, f"proxies.{pid}")
        for oid in sorted(linker.open_used):
            for version in linker.open_activities[oid]:
                for item in version.get("inputs") or []:
                    _open_input_target(linker, item, f"{version['_file']} {oid}")
        if (len(linker.proxies_used), len(linker.open_used)) == size:
            return


def open_background_activities(linker: Linker, version: str, commit: str | None) -> list[Activity]:
    """The open background activities an exported exchange reaches (ADR 0052), every location of
    one that follows the site, as activities of the database: code ``open:<id>``, or
    ``open:<id>:<location>``; inputs resolved under the open profile, the site inputs of a version at
    its own location (ADR 0085); emissions and resources by
    their biosphere3 UUID (an entry of ``biosphere:`` keyed by it corrects name and categories);
    the data-quality block in the metadata."""
    built: list[Activity] = []
    for oid in sorted(linker.open_used):
        for activity in sorted(linker.open_activities[oid], key=lambda a: a["location"]):
            code = f"open:{oid}:{activity['location']}" if oid in linker.open_site else f"open:{oid}"
            where = f"{activity['_file']} {oid} ({activity['location']})"
            row = {"code": code, "name": activity["name"], "reference product": activity["reference_product"], "unit": activity["unit"], "location": activity["location"]}
            exchanges = [{"name": row["name"], "amount": 1.0, "unit": row["unit"], "type": "production", "database": linker.db_name, "reference product": row["reference product"], "location": row["location"]}]
            for item in activity.get("inputs") or []:
                target = _open_input_target(linker, item, where)
                if oid in linker.open_site:
                    _at_own_location(linker, target, activity["location"])
                factor = target.pop("amount factor", 1.0)
                if target.get("_estimate"):
                    target["atlas proxy"] = target.pop("_estimate")
                key = f"open:{item['use']}" if "use" in item else f"open:{target['atlas code']}"
                exchanges.append({"amount": _number(item["amount"] * factor), "type": "technosphere", "atlas key": key, "comment": " ".join(item["source"].split()), **target})
            for kind in ("emissions", "resources"):
                for item in activity.get(kind) or []:
                    flow = item["flow"]
                    named = (linker.mappings["biosphere"].get(flow["uuid"]) or {}).get("flow") or flow
                    exchanges.append({
                        "amount": _number(item["amount"]), "type": "biosphere", "name": named["name"], "categories": "::".join(named["categories"]), "unit": flow["unit"],
                        "atlas key": f"{kind[:-1]}:{named['name']}", "atlas flow uuid": flow["uuid"], "comment": " ".join(item["source"].split()),
                    })
            quality = activity["data_quality"]
            sources = "; ".join(f"{s['citation']} ({s['licence']})" for s in quality["sources"])
            io = activity.get("input_output")
            comment = "\n".join([
                f"Atlas open background activity (lci/open, ADR 0052), {quality['status']}: {' '.join(activity['source'].split())}",
                *([f"{IO_LABEL[0].upper()}{IO_LABEL[1:]}: {io['model']} sector {io['sector']} ({io['sector_name']}), {io['region']}, "
                   f"converted from {io['currency']} at {io['price']['value']:g} {io['currency']} per {row['unit']} ({' '.join(io['price']['source'].split())})."] if io else []),
                f"Data quality: {quality['status']}; reference year {quality['reference_year']}; geography: {' '.join(quality['geography'].split())}. Sources: {sources}.",
                "Built from open data only: no licensed database's names, values or results.",
                f"Atlas LCI {version}; library commit {commit or 'unknown'}.",
            ])
            metadata = {
                "code": code, "reference product": row["reference product"], "unit": row["unit"], "location": row["location"], "type": "process", "production amount": 1,
                "comment": comment, "atlas open": oid, "atlas data quality": quality["status"], "atlas reference year": quality["reference_year"],
                "atlas geography": " ".join(quality["geography"].split()), "atlas sources": sources,
            }
            row["data_quality"] = {k: quality[k] for k in ("status", "sources", "reference_year", "geography") if k in quality}
            row["file"] = f"lci/{activity['_file']}"
            if io:
                row["input_output"] = io
                metadata["atlas input-output"] = f"{io['model']} {io['sector']} {io['region']} {io['currency']}"
            built.append(Activity(row, comment, metadata, exchanges))
    return built


def input_output_links(activities: list[Activity], open_activities: list[Activity]) -> dict:
    """ADR 0062: the input-output estimates of the open variant and the exchanges linked to them,
    per consuming activity: never presented as process data, so counted apart from the open
    activities (``datapackage.json`` ``background.input_output``, ``index.json``)."""
    estimates = {a.row["code"]: a.row["input_output"] for a in open_activities if a.row.get("input_output")}
    by_activity: dict[str, int] = {}
    for activity in activities:
        count = sum(1 for e in activity.exchanges if e.get("type") == "technosphere" and e.get("atlas code") in estimates)
        if count:
            by_activity[activity.row["code"]] = count
    return {
        "decision": "docs/adr/0062-an-input-output-backstop-for-the-open-background.md", "label": IO_LABEL,
        "estimates": [{"code": code, **io} for code, io in sorted(estimates.items())],
        "exchanges": sum(by_activity.values()), "by_activity": dict(sorted(by_activity.items())),
    }


def _link(consumer: dict, exchange: dict | str, provider: dict, kind: str, check: dict, plant: dict | None = None) -> dict:
    return {
        "consumer": consumer["code"],
        "key": exchange if isinstance(exchange, str) else exchange["key"],
        "provider": provider["code"],
        "kind": kind,
        "plant": plant["code"] if plant else None,
        "compatible": check["compatible"],
        "checks": check["checks"],
    }


def link_atlas(linker: Linker, process: Process, exchange: dict, row: dict, entry: dict, target: dict, report: Report, links: list[dict], chemical: str | None = None) -> None:
    """Name the Atlas activity an input linked to the background can link to instead
    (``prefer_atlas``): the market of its grade, else the plant (a warning), with the plant beside
    a market for pinning, and the compatibility check of each. *chemical* replaces the exchange's
    own (the chemical an estimate proxy stands for, ADR 0039)."""
    choice = linker.atlas_alternative(process, exchange, target["unit"], row["location"], chemical)
    if choice is None:
        return
    where = f"{process.pid}: {exchange['key']}"
    chemical = chemical or _chemical(process, exchange, linker.mappings, linker.registry)
    wanted = process.grades.get(exchange["key"])

    def warn(message: str) -> None:  # once per input, not once per co-product of the consumer
        if f"{where}: {message}" not in report.warnings:
            report.warn(where, message)

    if choice.target is None:
        links.append({"consumer": row["code"], "key": exchange["key"], "provider": None, "kind": "refused", "plant": None, "compatible": False,
                      "checks": {"grade": {"status": "mismatch", "text": "; ".join(choice.refused)}}})
        return
    # a utility serves only within its operating range: the chosen target's carrier (a market's,
    # else that of the plant beside it) must cover the exchange's
    supply = choice.target.get("carrier") or (choice.plant or {}).get("carrier")
    refusal = carrier_refusal(exchange.get("carrier"), supply)
    if refusal:
        warn(f"not linked inside the Atlas: {choice.target['name']} is outside its operating range ({refusal}); the background mapping is used")
        links.append({"consumer": row["code"], "key": exchange["key"], "provider": None, "kind": "refused", "plant": None, "compatible": False,
                      "checks": {"carrier": {"status": "mismatch", "text": f"{choice.target['code']}: {refusal}"}}})
        return
    market = choice.target if choice.target.get("market") else None
    outside = [(pid, other) for pid, other in choice.others if not market or other["code"] not in market["suppliers"]]
    if outside:
        used = f"{market['code']} is used, and does not take" if market else f"{choice.target['name']} is used, not"
        warn(f"several Atlas producers: {used} {', '.join(f'{pid}: {other['name']}' for pid, other in outside)}; link one explicitly (link.dataset) to choose")
    kind = "market" if market else "plant"
    if market is None and chemical not in linker.utilities:  # a site utility has no market yet (docs/markets.md)
        product = f"{chemical}/{choice.target['grade']}" if choice.target.get("grade") else chemical
        regions = f" (only markets of other regions, {(choice.region or {}).get('fallback')}: {', '.join(choice.unchosen)})" if choice.unchosen else ""
        warn(f"no market of {product}{regions}: the Atlas link goes to the plant gate of {choice.target['name']} (no distribution or losses); add a market in markets/{chemical}.yaml (docs/markets.md)")
    check = linker.check(chemical, wanted, choice.target, kind, exchange.get("carrier"))
    if not check["compatible"]:
        warn(f"Atlas link to {choice.target['code']}: {check['text']}")
    entry.update({
        "atlas activity": choice.target["name"], "atlas reference product": choice.target["reference product"], "atlas location": choice.target["location"],
        "atlas code": choice.target["code"], "atlas link": kind, "atlas check": check["text"],
    })
    if choice.plant is not None:
        plant_check = linker.check(chemical, wanted, choice.plant, "pinned", exchange.get("carrier"))
        entry.update({
            "atlas plant activity": choice.plant["name"], "atlas plant reference product": choice.plant["reference product"],
            "atlas plant location": choice.plant["location"], "atlas plant code": choice.plant["code"], "atlas plant check": plant_check["text"],
        })
    _regional_fields(entry, choice.markets, choice.fallback)
    links.append({**_link(row, exchange, choice.target, kind, check, choice.plant), "region": choice.region})


def _pin_fixed(mappings: dict, process: Process, exchange: dict) -> str | None:
    """ADR 0059: the reason a pinned input keeps its plant in an install for a region
    (``regional: {fixed: <reason>}`` on its exchange override), else None: it yields to the
    market of its product on the consumer's region chain."""
    override = mappings["exchanges"].get(f"{process.pid}/{exchange['key']}") or mappings["exchanges"].get(exchange["key"]) or {}
    fixed = (override.get("regional") or {}).get("fixed")
    return " ".join(fixed.split()) if fixed else None


def _regional_fields(entry: dict, markets: list[str], fallback: str | None) -> None:
    """ADR 0059: the regional markets an input may take (``atlas markets``, codes) and the one
    any location may take (``atlas market fallback``), for the installer to pick the market of
    the install location along the region hierarchy."""
    if markets:
        entry["atlas markets"] = " ".join(markets)
    if fallback:
        entry["atlas market fallback"] = fallback


def regional_summary(links: list[dict], hierarchy: rg.Hierarchy) -> dict:
    """``datapackage.json`` ``regions`` (ADR 0059): the hierarchy every regional fallback walks
    and how the build's Atlas inputs resolved against it, each consumer at its own location:
    a market of the region asked for (``regional``), a market further up the chain
    (``fallback``, each listed with its reason in ``atlas_links[].region``), the plant gate (no
    market on the chain), and pinned inputs (``link.dataset``), with those of them whose product
    has a market on the consumer's region chain (the build keeps the pin; an install for a region
    lets it yield to that market) and those kept in every region (``regional.fixed``)."""
    counts = {"regional": 0, "fallback": 0, "plant": 0, "pinned": 0, "pinned_bypassing_a_market": 0, "pinned_fixed": 0}
    for link in links:
        region = link.get("region")
        if not region:
            continue
        if link["kind"] == "pinned":
            counts["pinned"] += 1
            counts["pinned_fixed"] += bool(region.get("fixed"))
            available = {code.rsplit(":", 1)[1] for code in region["markets"]}
            if rg.resolve(available, region["requested"], hierarchy, last=None)[0]:
                counts["pinned_bypassing_a_market"] += 1
        elif region["used"] is None:
            counts["plant"] += 1
        else:
            counts["fallback" if region["fallback"] else "regional"] += 1
    return {
        "decision": "docs/adr/0059-regional-supply-chains-through-one-region-hierarchy.md",
        "file": "lci/regions.yaml", "source": hierarchy.source, "parents": dict(sorted(hierarchy.parents.items())),
        "last_fallback": rg.LAST_REGION, "links": counts,
    }


def _market_name(market: mk.Market, product: str) -> str:
    name = f"market for {product[:1].lower()}{product[1:]}"
    return f"{name} ({market.technology} technology)" if market.technology else name


def _market_producers(linker: Linker, market: mk.Market, pid: str) -> list[dict]:
    """The activities of *pid* that make the market's product (its grade): the current dataset
    beside a deprecated one, the study's beside a design case's own (ADR 0034). A market of the
    substance (no grade) takes a supplier's product of one grade of it when the supplier makes
    the substance itself under no other grade: a production mix of wood pulp weighs the pulps
    of its routes, and kraft-pulp-1 makes the grade ``wood-pulp/bleached-kraft`` (ADR 0047)."""
    rows = [(p, r) for p, r in linker.producers.get(market.chemical, []) if p == pid]
    found = [r for _, r in rows if r.get("grade") == market.grade]
    if not found and market.grade is None:
        grades = {r.get("grade") for _, r in rows}
        found = [r for _, r in rows] if len(grades) == 1 else []
    if len(found) > 1:  # a deprecated dataset beside its successor: the market takes the current one
        current = [r for r in found if not r.get("deprecated")]
        found = current if len(current) == 1 else found
    if len(found) > 1:  # a design case's own dataset beside the study's: the study's (ADR 0034)
        study = [r for r in found if not r.get("design_case")]
        found = study if len(study) == 1 else found
    return found


def build_markets(linker: Linker, products: reg.Registry, db_name: str, commit: str | None, version: str, report: Report, public: bool, links: list[dict]) -> tuple[list[Activity], list[dict]]:
    """The market activities (markets.py) and an entry per market for datapackage.json. A market
    is ``planned`` (not exported, with its reason), ``withheld`` (a supplier is not in a public
    build) or ``exported``. Registers the exported rows in *linker* (``market_rows``). Every entry
    carries ``coverage`` (ADR 0047): the share of the region's production covered by Atlas
    processes, by proxies and by gaps, for a production mix with route shares."""
    entries: dict[str, dict] = {}
    pending: dict[str, tuple[mk.Market, list[dict | None]]] = {}
    for market in linker.markets:
        entry = {
            "code": market.code, "product": market.product, "chemical": market.chemical, "grade": market.grade, "region": market.region,
            "layer": market.layer, "technology": market.technology, "path": market.path, "facts": market.facts(), "coverage": market.coverage(),
        }
        entries[market.code] = entry
        if market.planned:
            entry.update(status="planned", reason=" ".join(market.data["planned"].split()))
            continue
        suppliers: list[dict | None] = []
        withheld = []
        missing = False
        for supplier in market.suppliers:
            if "process" not in supplier:
                suppliers.append(None)  # an import (the other market, resolved below), or a route without an Atlas process (_route)
                continue
            found = _market_producers(linker, market, supplier["process"])
            if len(found) == 1:
                suppliers.append(found[0])
                continue
            missing = True
            if found:
                report.error(f"{market.path} {market.code}", f"supplier {supplier['process']} has {len(found)} activities of {market.product} (several datasets): the market cannot choose")
            elif public:
                withheld.append(supplier["process"])
            else:
                report.error(f"{market.path} {market.code}", f"supplier {supplier['process']} exports no activity of {market.product} (is it a product of its LCI dataset, with this grade?)")
        if missing and not withheld:  # reported: the build fails, and the suppliers no longer match their rows
            continue
        if withheld:
            entry.update(status="withheld", reason=f"supplier(s) {', '.join(withheld)} not in the public build")
            continue
        units = {s["unit"] for s in suppliers if s}
        if len(units) > 1:
            report.error(f"{market.path} {market.code}", f"its suppliers count the product in several units: {', '.join(sorted(units))}")
            continue
        pending[market.code] = (market, suppliers)

    # imports need the other market; a market whose import is withheld or planned is withheld too
    resolved = False
    while not resolved:
        resolved = True
        for code, (market, suppliers) in list(pending.items()):
            for supplier in market.suppliers:
                other = f"market:{market.product}:{supplier['market']}" if "market" in supplier else None
                if other and other not in pending:
                    entries[code].update(status="withheld", reason=f"imports from {other}, which is {entries.get(other, {}).get('status', 'not defined')}")
                    del pending[code]
                    resolved = False
                    break

    for code, (market, suppliers) in pending.items():
        unit = next((s["unit"] for s in suppliers if s), None)
        reference = (products.grade(market.chemical, market.grade) or {}).get("name") or (products.chemicals.get(market.chemical) or {}).get("name", market.chemical)
        linker.market_rows[code] = {
            "code": code, "name": _market_name(market, reference), "reference product": reference, "unit": unit or "kilogram",
            "location": market.region, "chemical": market.chemical, "grade": market.grade, "market": True, "layer": market.layer,
            "suppliers": [s["code"] for s in suppliers if s],
        }
    built: list[Activity] = []
    for code, (market, suppliers) in pending.items():
        row = linker.market_rows[code]
        for number, supplier in enumerate(market.suppliers):
            if "market" in supplier:
                suppliers[number] = linker.market_rows[f"market:{market.product}:{supplier['market']}"]
        activity, notes, routes = _market_activity(linker, market, row, suppliers, report, db_name, commit, version, links, public)
        if activity is not None:
            linked = [{"code": s["code"], "share": _number(w)} for s, w in zip(suppliers, market.weights()) if s]
            # a route's stand-in, an Atlas process, is a supplier too (for the publication of the market); a gap is not
            linked += [{"code": r["proxy"]["code"], "share": _number(r["share"]), "proxy": r["technology"]} for r in routes if r["covered_by"] == "proxy" and r["proxy"].get("code")]
            entries[code].update(
                status="exported", name=row["name"], reference_product=row["reference product"], unit=row["unit"], location=row["location"],
                gross=_number(market.gross()), suppliers=linked,
                not_exported=notes, consumption=(market.data.get("consumption") or {"trade_source": market.data.get("trade_source")}),
                excluded=market.data.get("excluded") or [], coverage=market.coverage(routes) if market.statistic else entries[code]["coverage"],
            )
            built.append(activity)
    return sorted(built, key=lambda a: a.row["code"]), [entries[m.code] for m in linker.markets]


def _share_note(weight: float, basis: dict) -> str:
    """A market exchange's comment: its share, then ``(<status>: <source>)`` (lci_activities.MARKET_NOTE)."""
    where = "; ".join(x for x in (basis.get("locator"), basis.get("url"), f"accessed {basis['accessed']}" if basis.get("accessed") else None) if x)
    return f"share {weight:.4g} ({basis['status']}: {' '.join(basis['source'].split())}{f' [{where}]' if where else ''})"


def _route(linker: Linker, market: mk.Market, row: dict, supplier: dict, weight: float, gross: float, report: Report, links: list[dict], public: bool) -> tuple[dict | None, dict]:
    """A route of a production mix without an Atlas process (ADR 0047): linked to its proxy and
    marked an estimate, or exported unlinked (``atlas gap``) with its reason; never dropped and
    never renormalised over the other routes. Returns the exchange (None when it failed) and the
    route as resolved, for ``coverage``. A proxy this build cannot use leaves the route a gap."""
    where = f"{market.path} {market.code}"
    technology = supplier["technology"]
    key = f"route:{technology}"
    exchange = {"amount": _number(weight * gross), "type": "technosphere", "atlas key": key, "comment": _share_note(weight, supplier["share"])}
    route = {"technology": technology, "share": weight}
    gap = " ".join(supplier["gap"].split()) if "gap" in supplier else None
    proxy = supplier.get("proxy")
    reason = " ".join(proxy["reason"].split()) if proxy else ""
    if proxy and proxy.get("process"):
        found = _market_producers(linker, market, proxy["process"])
        if len(found) == 1:
            provider = found[0]
            check = linker.check(market.chemical, market.grade, provider, "supply")
            exchange.update({
                **linker._own(provider), "atlas code": provider["code"], "atlas link": "proxy", "atlas check": check["text"],
                "atlas estimate": f"ESTIMATE (ADR 0047): the route {technology} has no Atlas process; {provider['name']} ({proxy['process']}) stands in for it: {reason}",
            })
            links.append(_link(row, key, provider, "proxy", check))
            route.update(covered_by="proxy", proxy={"process": proxy["process"], "code": provider["code"], "reason": reason})
            return exchange, route
        if found:
            report.error(where, f"route {technology}: proxy {proxy['process']} has {len(found)} activities of {market.product} (several datasets): the market cannot choose")
            return None, route
        if not public:
            report.error(where, f"route {technology}: proxy {proxy['process']} exports no activity of {market.product} (is it a product of its LCI dataset, with this grade?)")
            return None, route
        gap = f"its proxy {proxy['process']} is not in the public build ({reason})"
    elif proxy:
        use = proxy["use"]
        if use not in linker.mappings["technosphere"]:
            report.error(where, f"route {technology}: proxy uses unknown technosphere entry {use!r} (lci/mappings.yaml technosphere)")
            return None, route
        try:
            target = linker.technosphere(use, row["unit"], f"{where} {key}")
        except OpenGap as failure:  # ADR 0052: the open variant, a route whose proxy has no open target
            target = None
            gap = str(failure).removeprefix(f"{where} {key}: ")
            report.open_other.append({"activity": market.code, "path": market.path, "key": key, "reason": gap})
            report.missing_open(failure)
        except BuildError as failure:
            report.errors.append(str(failure))
            return None, route
        estimate = target.pop("_estimate", None) if target is not None else None
        if estimate and linker.mappings["proxies"][estimate]["chemical"] != market.chemical:
            report.error(where, f"route {technology}: proxy uses the estimate proxy {estimate!r}, which stands for {linker.mappings['proxies'][estimate]['chemical']}, not {market.chemical}")
            return None, route
        problem = (linker.refused.get(estimate) or linker.unavailable.get(estimate)) if estimate else None
        if target is None:
            pass  # a gap, below
        elif problem:
            if estimate in linker.refused:
                linker.attempted.add(estimate)
            gap = f"its proxy, the estimate proxy {estimate!r}, cannot be used in this build: {problem}"
        else:
            if estimate:
                linker.proxies_used.add(estimate)
                exchange["atlas proxy"] = estimate
            if "amount factor" in target:  # ADR 0052: an open target counting a content of a product
                exchange["amount"] = _number(exchange["amount"] * target.pop("amount factor"))
            exchange.update({
                **target,
                "atlas estimate": f"ESTIMATE (ADR 0047): the route {technology} has no Atlas process; {target['name']} ({use}) stands in for it: {reason}",
            })
            route.update(covered_by="proxy", proxy={"use": use, "reason": reason})
            return exchange, route
    product = row["reference product"]
    exchange.update({
        "name": f"{product[:1].lower()}{product[1:]}, {technology} route (no Atlas process)", "unit": row["unit"],
        "atlas gap": f"unlinked, no Atlas process of the route {technology}: {gap}",
        **_route_stand_in(linker, market, row),
    })
    route.update(covered_by="gap", gap=gap)
    return exchange, route


def _route_stand_in(linker: Linker, market: mk.Market, row: dict) -> dict:
    """ADR 0059: the background activity the installer links a route without an Atlas process to
    (``atlas stand-in ...``), in the default variant: the market product's own entry of
    lci/mappings.yaml (named as its chemical, of the market's unit, at a fixed location), the
    background market a consumer takes without the Atlas. The route stays a gap of the market's
    coverage; install reports the stand-in as an estimate, and leaves a route without one out
    (a cut-off). None in the open variant, whose profile counts such routes as gaps of the market
    (an open target of the product would be the Atlas market itself)."""
    entry = linker.mappings["technosphere"].get(market.chemical) or {}
    activity = entry.get("activity")
    if linker.background == "open" or market.grade or not activity or "proxy" in entry:
        return {}
    if activity["unit"] != row["unit"] or activity["location"] == "site":
        return {}
    return {"atlas stand-in activity": activity["name"], "atlas stand-in reference product": activity["reference_product"], "atlas stand-in location": activity["location"]}


def _market_activity(linker: Linker, market: mk.Market, row: dict, suppliers: list[dict | None], report: Report, db_name: str, commit: str | None, version: str, links: list[dict], public: bool = False) -> tuple[Activity | None, list[str], list[dict]]:
    where = f"{market.path} {market.code}"
    gross = market.gross()
    exchanges = [{"name": row["name"], "amount": 1.0, "unit": row["unit"], "type": "production", "database": db_name, "reference product": row["reference product"], "location": row["location"]}]
    notes: list[str] = []
    lines_supply = []
    routes: list[dict] = []
    unlinked: list[str] = []
    estimated = 0
    failed = False
    for supplier, weight, provider in zip(market.suppliers, market.weights(), suppliers):
        if "gap" in supplier or "proxy" in supplier:
            exchange, route = _route(linker, market, row, supplier, weight, gross, report, links, public)
            routes.append(route)
            if exchange is None:
                failed = True
                continue
            exchanges.append(exchange)
            if route["covered_by"] == "gap":
                unlinked.append(f"{route['technology']} {weight * 100:.1f} %")
                lines_supply.append(f"route {route['technology']} (no Atlas process, unlinked) {weight * 100:.1f} %")
            else:
                estimated += 1
                lines_supply.append(f"route {route['technology']} (proxy {exchange['name']}, an estimate) {weight * 100:.1f} %")
            continue
        if market.statistic:
            routes.append({"technology": supplier.get("technology"), "share": weight, "covered_by": "atlas", "process": supplier["process"], "code": provider["code"]})
        kind = "import" if "market" in supplier else "supply"
        check = linker.check(market.chemical, market.grade, provider, kind)
        key = f"supplier:{supplier.get('process') or supplier['market']}"
        basis = supplier.get("share") or supplier["production_volume"]
        exchanges.append({
            "amount": _number(weight * gross), "type": "technosphere", **linker._own(provider), "atlas key": key, "atlas code": provider["code"],
            "atlas link": kind, "atlas check": check["text"], "comment": _share_note(weight, basis),
        })
        links.append(_link(row, key, provider, kind, check))
        lines_supply.append(f"{provider['name']} | {provider['reference product']} {weight * 100:.1f} %")
        for leg in supplier.get("transport") or []:
            failed |= _leg(linker, market, leg, weight * gross, f"transport:{supplier.get('process') or supplier['market']}:{leg['mode']}", exchanges, notes, report)
    for leg in market.data.get("distribution") or []:
        failed |= _leg(linker, market, leg, gross, f"distribution:{leg['mode']}", exchanges, notes, report)
    mass = gross
    for loss in market.data.get("losses") or []:
        lost = mass * float(loss["fraction"])
        mass -= lost
        component = loss.get("released_as")
        text = f"{loss['kind']} {float(loss['fraction']) * 100:.3g} % ({loss['status']}: {' '.join(loss['source'].split())})"
        if component is None:
            notes.append(f"loss:{loss['kind']} {_number(lost):g} {row['unit']} per {row['unit']}: lost, no release named")
        elif component in linker.mappings["biosphere"]:
            if row["unit"] != "kilogram":
                report.error(where, f"loss {loss['kind']} released as {component}: the product is counted in {row['unit']}, a release needs kilogram")
                failed = True
                continue
            if len(_entry_flows(linker.mappings["biosphere"][component])) > 1 or "basis" in linker.mappings["biosphere"][component]:
                report.error(where, f"loss {loss['kind']} released as {component}, an entry that scales or splits a release (ADR 0055): a market's loss names an entry of one flow at 1 kg per kg")
                failed = True
                continue
            flow = linker.mappings["biosphere"][component]["flow"]
            exchanges.append({"amount": _number(lost), "type": "biosphere", "name": flow["name"], "categories": "::".join(flow["categories"]), "unit": "kilogram",
                              "atlas key": f"loss:{loss['kind']}", "comment": text})
        elif component in linker.mappings["pass_through"]:
            notes.append(f"loss:{loss['kind']} {_number(lost):g} {row['unit']} per {row['unit']} released as {component} (an atmospheric constituent, as lci/mappings.yaml pass_through: no burden, not exported)")
        else:
            report.error(where, f"loss {loss['kind']} released as {component!r}, which is neither in lci/mappings.yaml biosphere nor in pass_through")
            failed = True
    if failed:
        return None, notes, routes
    consumption = market.data.get("consumption")
    if consumption:
        statement = f"Consumption: {'equals production' if consumption['equals_production'] else 'differs from production'}: {' '.join(consumption['reason'].split())}"
    elif market.layer == "consumption-mix":
        statement = f"Consumption mix from trade data: {' '.join(market.data['trade_source'].split())}"
    else:
        statement = f"One technology ({market.technology}): chosen explicitly, never the default link of an input."
    lines = [
        f"ChemE-as-Code Process Atlas market {market.code}: {mk.ROUTE_SHARES if market.statistic else mk.LAYERS[market.layer]} ({market.path}, docs/markets.md).",
        f"System model: {SYSTEM_MODELS[linker.model]} ({METHODOLOGY_DOCUMENT}, methodology {METHODOLOGY_VERSION}).",
        f"1 {row['unit']} of {row['reference product']} delivered in {row['location']}; {_number(gross):g} {row['unit']} taken from the suppliers (losses on the way).",
        "Suppliers: " + "; ".join(lines_supply) + ".",
        *([_coverage_line(market, routes)] if market.statistic else []),
        statement,
        "Every share, volume, distance and loss has its status (cited, calculated, assumed) and source in datapackage.json (markets) and the market file.",
    ]
    if notes:
        lines.append("Not exported: " + "; ".join(notes) + ".")
    if market.data.get("excluded"):
        lines.append("Outside the market: " + "; ".join(" ".join(x.split()).rstrip(".") for x in market.data["excluded"]) + ".")
    lines.append(f"Atlas LCI {version}; library commit {commit or 'unknown'}.")
    comment = "\n".join(lines)
    metadata = {
        "code": row["code"], "reference product": row["reference product"], "unit": row["unit"], "location": row["location"], "type": "process",
        "production amount": 1, "comment": comment, "atlas market": market.code, "atlas layer": market.layer,
        "atlas system model": linker.model, "atlas methodology version": METHODOLOGY_VERSION,
    }
    if market.statistic:
        coverage = market.coverage(routes)
        metadata["atlas coverage"] = f"atlas {coverage['atlas']:.4g}, proxy {coverage['proxy']:.4g}, gap {coverage['gap']:.4g} ({market.statistic['basis']} {market.statistic['year']})"
    # ADR 0052: in the open variant a transport leg without an open target is a gap of the market too
    unlinked += [e["atlas key"] for e in exchanges if e.get("atlas gap") and not str(e["atlas key"]).startswith("route:")]
    if unlinked:
        metadata["atlas gaps"] = len(unlinked)
        metadata["atlas preliminary"] = True
    if estimated:
        metadata["atlas estimates"] = estimated
    return Activity(row, comment, metadata, exchanges), notes, routes


def _coverage_line(market: mk.Market, routes: list[dict]) -> str:
    """The market comment's statement of its route shares and what covers them (ADR 0047)."""
    statistic, coverage = market.statistic, market.coverage(routes)
    area = f", covering {' '.join(statistic['area'].split())}" if statistic.get("area") else ""
    gaps = [f"{r['technology']} {r['share'] * 100:.1f} %" for r in routes if r["covered_by"] == "gap"]
    return (
        f"Route shares of the region's {statistic['basis']} in {statistic['year']}{area}, from an open statistic (ADR 0047): "
        f"Atlas processes {coverage['atlas'] * 100:.1f} %, proxies {coverage['proxy'] * 100:.1f} %, gaps {coverage['gap'] * 100:.1f} %"
        + (f" ({'; '.join(gaps)}: exported unlinked, not renormalised over the other routes)" if gaps else "")
        + ". A supplier is the Atlas design as built, not a plant of the region; its background follows install(location=...)."
    )


def _leg(linker: Linker, market: mk.Market, leg: dict, mass: float, key: str, exchanges: list[dict], notes: list[str], report: Report) -> bool:
    """A transport leg as ton kilometer of its technosphere entry (``mass`` kg carried per unit
    delivered); a leg without one (a pipeline) is recorded only. True when it failed."""
    distance = float(leg["distance"]["value"])
    text = f"{leg['mode']} {distance:g} km ({leg['distance']['status']}: {' '.join(leg['distance']['source'].split())})"
    if not leg.get("use"):
        notes.append(f"{key} {distance:g} km: no background activity (driven by the producer's delivery pressure; pipeline infrastructure outside the market)")
        return False
    if leg["use"] not in linker.mappings["technosphere"]:
        report.error(f"{market.path} {market.code}", f"transport {leg['mode']} uses unknown technosphere entry {leg['use']!r}")
        return True
    try:
        target = linker.technosphere(leg["use"], "ton kilometer", f"{market.path} {market.code} {key}")
    except OpenGap as failure:
        # ADR 0052: the open variant, a transport without an open target: exported unlinked, a gap of the market
        reason = str(failure).removeprefix(f"{market.path} {market.code} {key}: ")
        report.open_other.append({"activity": market.code, "path": market.path, "key": key, "reason": reason})
        report.missing_open(failure)
        exchanges.append({"amount": _number(mass / 1000.0 * distance), "type": "technosphere", "name": f"transport, {leg['mode']}", "unit": "ton kilometer",
                          "atlas key": key, "comment": text, "atlas gap": f"unlinked, {reason}"})
        return False
    except BuildError as failure:
        report.errors.append(str(failure))
        return True
    if target.pop("_estimate", None):
        report.error(f"{market.path} {market.code}", f"transport {leg['mode']} uses {leg['use']!r}, an estimate proxy (ADR 0039): a market leg links a transport activity")
        return True
    exchanges.append({"amount": _number(mass / 1000.0 * distance), "type": "technosphere", **target, "atlas key": key, "comment": text})
    return False


def multi_output_datasets(processes: list[Process], activities: list[Activity], products: reg.Registry) -> list[dict]:
    """The unallocated multi-output form of every exported dataset, for the writers of
    ``export_formats.py``: plain data from the same linking as the workbook (no second source of
    truth). Per dataset: its products (every product, a share of 0 included, with the allocation
    properties the dataset or study states: mass for a product in kg, exergy, energy, price) and
    its other exchanges with their amounts per basis (``_unallocated``), linked as in the
    workbook's activities."""
    by_dataset: dict[tuple[str, str], list[Activity]] = {}
    for activity in activities:
        by_dataset.setdefault((activity.metadata["atlas process"], activity.metadata["atlas dataset"]), []).append(activity)
    found = []
    for process in processes:
        for dataset in process.datasets:
            allocated = by_dataset.get((process.pid, dataset.data["id"]))
            if not allocated:
                continue
            first = allocated[0]
            items = []
            for row in _product_rows(process, dataset, products, all_products=True):
                exchange = next(e for e in dataset.data["exchanges"] if e["key"] == row["key"])
                given = _properties(exchange, dataset.allocation)
                properties = {"mass": 1.0} if exchange["unit"] == "kg" else {}
                properties.update({k: float(v) for k, v in given.items() if v is not None})
                items.append(
                    {
                        **{k: row[k] for k in ("code", "name", "reference product", "unit", "location", "key", "amount", "chemical", "grade", "state")},
                        "share": dataset.shares.get(row["key"], 0.0),
                        "properties": properties,
                        "properties_source": " ".join(str((exchange.get("properties") or {}).get("source") or "").split()),
                    }
                )
            exchanges = []
            for entry in first.exchanges[1:]:
                amount = entry["_unallocated"]
                # the lognormal of the amount per basis: the same spread, its own location
                moved = {k: v for k, v in entry.items() if k not in ("_unallocated", "loc", "negative")}
                moved["amount"] = amount
                if entry.get("uncertainty type") == 2 and amount != 0:
                    moved["loc"] = _number(math.log(abs(amount)))
                    if amount < 0:
                        moved["negative"] = True
                exchanges.append(moved)
            notes = [line for line in first.comment.splitlines() if line.startswith(("Not exported:", "Excluded by the cut-off", "DEPRECATED:", "UNLINKED"))]
            version, _ = _dataset_version(dataset)
            found.append(
                {
                    "code": f"{process.pid}:{dataset.data['id']}",
                    "process": process.pid,
                    "dataset": dataset.data["id"],
                    "path": dataset.path,
                    "uuid": dataset.data.get("uuid"),
                    "name": first.row["name"],
                    "title": process.manifest.get("title", process.pid),
                    "maturity": process.manifest.get("maturity", ""),
                    "location": first.row["location"],
                    "basis": dataset.data.get("basis", "1 h of operation"),
                    "version": version,
                    "valid_until": dataset.data.get("valid_until"),
                    "technology": dataset.data.get("technology"),
                    "description": dataset.data.get("description"),
                    "allocation": {"method": dataset.allocation.get("method", "mass"), "rule": dataset.rule, "reason": dataset.reason, "source": dataset.allocation_source},
                    "products": items,
                    "exchanges": exchanges,
                    "notes": notes,
                }
            )
    return found


# --- workbook --------------------------------------------------------------------------------


def _activity_block(activity: Activity) -> list[list[Any]]:
    rows: list[list[Any]] = [["Activity", activity.row["name"]]]
    rows.extend([key, value] for key, value in activity.metadata.items())
    rows.append(["Exchanges"])
    columns = [c for c in EXCHANGE_COLUMNS if any(c in e for e in activity.exchanges)]
    rows.append(list(columns))
    for exchange in activity.exchanges:
        rows.append([exchange.get(c) for c in columns])
    rows.append([])
    return rows


def write_workbook(path: Path, db_name: str, database_meta: dict, activities: list[Activity], proxies: list[Activity], about: list[str], markets: list[Activity] | None = None, open_activities: list[Activity] | None = None, tables: dict[str, list[list[Any]]] | None = None) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "about"
    # A1 = "skip": bw2io's ExcelImporter ignores this sheet.
    ws.append(["skip"])
    for line in about:
        ws.append([line])
    ws = wb.create_sheet("database")
    ws.append(["Database", db_name])
    for key, value in database_meta.items():
        ws.append([key, value])
    sheets: dict[str, list[Activity]] = {}
    for activity in activities:
        sheets.setdefault(activity.metadata["atlas process"], []).append(activity)
    for pid, group in sorted(sheets.items()):
        ws = wb.create_sheet(pid[:31])
        for activity in group:
            for row in _activity_block(activity):
                ws.append(row)
    if markets:
        ws = wb.create_sheet("markets")
        for activity in markets:
            for row in _activity_block(activity):
                ws.append(row)
    if proxies:
        ws = wb.create_sheet("proxies")
        for activity in proxies:
            for row in _activity_block(activity):
                ws.append(row)
    if open_activities:  # ADR 0052, the open variant only
        ws = wb.create_sheet("open background")
        for activity in open_activities:
            for row in _activity_block(activity):
                ws.append(row)
    for title, rows in (tables or {}).items():  # ADR 0060: skipped by the importer (A1 = skip)
        ws = wb.create_sheet(title)
        for row in rows:
            ws.append(row)
    wb.properties.creator = "ChemE-as-Code Process Atlas (build_lci.py)"
    wb.properties.created = FIXED_TIME
    wb.properties.modified = FIXED_TIME
    buffer = io.BytesIO()
    wb.save(buffer)
    _normalise_zip(buffer.getvalue(), path)


def _normalise_zip(raw: bytes, path: Path) -> None:
    """Rewrite the xlsx with fixed entry dates and document timestamps (openpyxl stamps the
    save time into docProps/core.xml and every zip entry)."""
    stamp = FIXED_TIME.strftime("%Y-%m-%dT%H:%M:%SZ")
    out = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(raw)) as source, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as target:
        for info in source.infolist():
            data = source.read(info.filename)
            if info.filename == "docProps/core.xml":
                text = data.decode("utf-8")
                text = re.sub(r"(<dcterms:(?:created|modified)[^>]*>)[^<]*(</dcterms:)", rf"\g<1>{stamp}\g<2>", text)
                data = text.encode("utf-8")
            entry = zipfile.ZipInfo(info.filename, date_time=(1980, 1, 1, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o644 << 16
            target.writestr(entry, data)
    path.write_bytes(out.getvalue())


# --- change report ---------------------------------------------------------------------------

#: Exchange fields that say what an exchange links to (the database name is left out: it carries
#: the version, so it changes in every release).
LINK_FIELDS = ("name", "reference product", "unit", "location", "categories")


def read_workbook(path: Path) -> dict[str, dict]:
    """The activities of an Atlas workbook by code, read as bw2io's ExcelImporter reads them
    (sections by their first cell): ``{code: {"name", "meta", "exchanges"}}``."""
    from openpyxl import load_workbook

    found: dict[str, dict] = {}
    wb = load_workbook(path, read_only=True, data_only=True)
    for ws in wb:
        rows = [list(r) for r in ws.iter_rows(values_only=True)]
        if not rows or rows[0][0] in ("skip", "Database"):
            continue
        current: dict | None = None
        columns: list | None = None
        for row in rows:
            first = row[0] if row else None
            if first == "Activity":
                current, columns = {"name": row[1], "meta": {}, "exchanges": []}, None
            elif current is None or first is None:
                continue
            elif first == "Exchanges":
                columns = []
            elif columns == []:
                columns = [c for c in row if c is not None]
            elif columns:
                current["exchanges"].append({c: v for c, v in zip(columns, row) if v is not None})
            else:
                current["meta"][first] = row[1]
                if first == "code":
                    found[row[1]] = current
    wb.close()
    return found


def _by_exchange(exchanges: list[dict]) -> dict[str, dict]:
    """Exchanges by ``<type> <atlas key>`` (a repeated key gets ``#2``, ``#3``)."""
    keyed: dict[str, dict] = {}
    for exchange in exchanges:
        base = f"{exchange.get('type')} {exchange.get('atlas key') or exchange.get('name')}"
        key, number = base, 1
        while key in keyed:
            number += 1
            key = f"{base}#{number}"
        keyed[key] = exchange
    return keyed


def _diff_activity(old: list[dict], new: list[dict]) -> dict:
    before, after = _by_exchange(old), _by_exchange(new)
    changed = []
    for key in sorted(before.keys() & after.keys()):
        a, b = before[key], after[key]
        entry: dict[str, Any] = {"exchange": key}
        x, y = float(a.get("amount") or 0), float(b.get("amount") or 0)
        if not math.isclose(x, y, rel_tol=1e-9, abs_tol=1e-15):
            entry["amount"] = [x, y]
            entry["relative_change"] = _number((y - x) / x) if x else None
        link_a, link_b = ({f: e.get(f) for f in LINK_FIELDS if e.get(f) is not None} for e in (a, b))
        if link_a != link_b:
            entry["link"] = [link_a, link_b]
        if len(entry) > 1:
            changed.append(entry)
    diff = {"added": sorted(after.keys() - before.keys()), "removed": sorted(before.keys() - after.keys()), "changed": changed}
    return {k: v for k, v in diff.items() if v}


def _datasets(package: dict) -> dict[tuple[str, str], dict]:
    return {(p["id"], d["id"]): d for p in package.get("processes", []) for d in p.get("datasets", [])}


def _coverage_of(entry: dict | None) -> dict | None:
    """A market's ``{atlas, proxy, gap}`` shares (ADR 0047), None without route shares."""
    coverage = (entry or {}).get("coverage") or {}
    return {k: coverage.get(k) for k in mk.COVERED_BY} if coverage.get("statistic") else None


def market_changes(old_package: dict, package: dict) -> list[dict]:
    """Per market whose status or coverage changed: the share of production covered by Atlas
    processes, by proxies and by gaps before and after (ADR 0047). A build before ADR 0047 has no
    coverage: its markets count as without route shares."""
    before = {m["code"]: m for m in old_package.get("markets") or []}
    after = {m["code"]: m for m in package.get("markets") or []}
    found = []
    for code in sorted(before.keys() | after.keys()):
        a, b = before.get(code), after.get(code)
        status = [(a or {}).get("status"), (b or {}).get("status")]
        coverage = [_coverage_of(a), _coverage_of(b)]
        if a is None or b is None or status[0] != status[1] or coverage[0] != coverage[1]:
            change = "added" if a is None else "removed" if b is None else "changed"
            statistic = ((b or a).get("coverage") or {}).get("statistic")
            found.append({"code": code, "change": change, "status": status, "coverage": coverage, "statistic": statistic})
    return found


def change_report(previous: Path, package: dict, workbook: Path) -> dict:
    """What changed since the build in *previous* (a folder holding ``lci/`` or the ``lci/``
    folder itself), per dataset and per activity, at exchange level."""
    folder = previous / "lci" if (previous / "lci" / "datapackage.json").is_file() else previous
    if not (folder / "datapackage.json").is_file():
        raise BuildError(f"--previous {previous}: no datapackage.json (expected an Atlas LCI build folder)")
    old_package = json.loads((folder / "datapackage.json").read_text(encoding="utf-8"))
    old_workbook = folder / old_package["resources"][0]["path"]
    if not old_workbook.is_file():
        raise BuildError(f"--previous {previous}: {old_workbook.name} is missing")
    old, new = read_workbook(old_workbook), read_workbook(workbook)

    datasets = []
    before, after = _datasets(old_package), _datasets(package)
    for key in sorted(before.keys() | after.keys()):
        a, b = before.get(key), after.get(key)
        entry: dict[str, Any] = {"process": key[0], "dataset": key[1]}
        if a is None:
            entry["status"] = "added"
        elif b is None:
            entry["status"] = "removed"
        else:
            content = a.get("content_sha256") != b.get("content_sha256") if a.get("content_sha256") else None
            old_alloc, new_alloc = a.get("allocation", {}), b.get("allocation", {})
            method = old_alloc.get("method") != new_alloc.get("method")
            # the shares change with the study's prices or a curated rule, not only with the dataset file
            allocation_changed = method or old_alloc.get("shares") != new_alloc.get("shares")
            entry["status"] = "changed" if content or allocation_changed else "unchanged" if content is False else "unknown"
            entry["content_changed"] = content
            entry["allocation_changed"] = allocation_changed
            if method:
                entry["allocation"] = [old_alloc.get("method"), new_alloc.get("method")]
            # governance: a changed dataset gets a new version (docs/governance.md)
            entry["version_not_raised"] = bool(content or allocation_changed) and a.get("version") == b.get("version")
        entry["version"] = [(a or {}).get("version"), (b or {}).get("version")]
        datasets.append(entry)

    changed = {}
    for code in sorted(old.keys() & new.keys()):
        diff = _diff_activity(old[code]["exchanges"], new[code]["exchanges"])
        if diff:
            changed[code] = diff
    old_model = old_package.get("system_model") or {}
    return {
        "schema": CHANGES_SCHEMA,
        "from": {"version": old_package.get("version"), "database": old_package.get("name"), "library_commit": (old_package.get("library") or {}).get("commit"),
                 "system_model": old_model.get("id", "unrecorded"), "methodology_version": (old_model.get("methodology") or {}).get("version", "unrecorded")},
        "to": {"version": package["version"], "database": package["name"], "library_commit": package["library"]["commit"],
               "system_model": package["system_model"]["id"], "methodology_version": package["system_model"]["methodology"]["version"]},
        "impact": reference_impacts.compare(old, new, old_package.get("name"), package["name"], datasets),
        "datasets": datasets,
        "markets": market_changes(old_package, package),
        "activities": {"added": sorted(new.keys() - old.keys()), "removed": sorted(old.keys() - new.keys()), "changed": changed},
    }


def changes_markdown(changes: dict) -> str:
    a, b = changes["from"], changes["to"]
    lines = [
        f"# Change report: {a['database']} -> {b['database']}",
        "",
        (
            f"Library commit {a['library_commit'] or 'unknown'} -> {b['library_commit'] or 'unknown'}. "
            f"System model {a['system_model']} -> {b['system_model']}; methodology {a['methodology_version']} -> {b['methodology_version']}."
        ),
        "",
        "## Datasets",
        "",
        "| process | dataset | status | version | note |",
        "|---|---|---|---|---|",
    ]
    for d in changes["datasets"]:
        note = []
        if d.get("version_not_raised"):
            note.append(f"{'content' if d.get('content_changed') else 'allocation'} changed, version not raised")
        if d.get("allocation"):
            note.append(f"allocation {d['allocation'][0]} -> {d['allocation'][1]}")
        elif d.get("allocation_changed"):
            note.append("allocation shares changed")
        lines.append(f"| {d['process']} | {d['dataset']} | {d['status']} | {d['version'][0] or '-'} -> {d['version'][1] or '-'} | {'; '.join(note)} |")
    lines += ["", *reference_impacts.markdown(changes)]
    if changes.get("markets"):
        def shares(coverage: dict | None) -> str:
            return "no route shares" if coverage is None else ", ".join(f"{k} {coverage[k] * 100:.1f} %" for k in mk.COVERED_BY)

        lines += [
            "## Markets", "",
            "Share of the region's production covered by Atlas processes, proxies and gaps (ADR 0047).", "",
            "| market | change | status | coverage before | coverage after |", "|---|---|---|---|---|",
        ]
        for m in changes["markets"]:
            lines.append(f"| `{m['code']}` | {m['change']} | {m['status'][0] or '-'} -> {m['status'][1] or '-'} | {shares(m['coverage'][0])} | {shares(m['coverage'][1])} |")
        lines.append("")
    activities = changes["activities"]
    lines += ["## Activities", ""]
    for what in ("added", "removed"):
        for code in activities[what]:
            lines.append(f"- {what}: `{code}`")
    for code, diff in activities["changed"].items():
        lines += ["", f"### `{code}`", ""]
        for key in diff.get("added", []):
            lines.append(f"- added: {key}")
        for key in diff.get("removed", []):
            lines.append(f"- removed: {key}")
        for entry in diff.get("changed", []):
            parts = []
            if "amount" in entry:
                rel = entry.get("relative_change")
                parts.append(f"amount {entry['amount'][0]:.6g} -> {entry['amount'][1]:.6g}" + (f" ({rel * 100:+.2f} %)" if rel is not None else ""))
            if "link" in entry:
                parts.append(f"link {entry['link'][0].get('name')} -> {entry['link'][1].get('name')}")
            lines.append(f"- changed: {entry['exchange']}: {'; '.join(parts)}")
    if not activities["added"] and not activities["removed"] and not activities["changed"]:
        lines.append("No activity changed.")
    return "\n".join(lines) + "\n"


# --- build -----------------------------------------------------------------------------------


#: Dataset fields recorded as they are in ``datapackage.json``, beside the ones the
#: builder reads: identity, geography, technology, classification.
DOCUMENTATION = ("uuid", "geography", "time", "technology", "technology_level", "classification", "production_volume", "data_generator")
#: Review types, weakest first (core ``ReviewType``).
REVIEW_ORDER = ("none", "internal", "independent-external", "panel")


def _review(value: Any) -> dict:
    """A dataset's review as ``{status, records}``: ``status`` is ``unreviewed``, or the
    strongest type of its records (internal, independent-external, panel). Core accepts a list
    of records, one record, or ``unreviewed``; an absent review is unreviewed."""
    if value in (None, "", "unreviewed", "none"):
        return {"status": "unreviewed"}
    records = [value] if isinstance(value, dict) else [r for r in value if isinstance(r, dict)] if isinstance(value, list) else []
    types = [r.get("type") for r in records if r.get("type") in REVIEW_ORDER and r.get("type") != "none"]
    records = [r for r in records if r.get("type") != "none"]
    return {"status": max(types, key=REVIEW_ORDER.index), "records": records} if types else {"status": "unreviewed"}


def _screening_shares(built: Built) -> dict[tuple[str, str], dict]:
    """ADR 0077: count each input key once across allocated co-products."""
    screening = {a.row["code"] for a in built.open_activities if a.row["data_quality"]["status"] == "screening"}
    inputs = {}
    for activity in built.activities:
        meta = activity.metadata
        keys = inputs.setdefault((meta["atlas process"], meta["atlas dataset"]), {})
        for exc in activity.exchanges:
            if exc["type"] == "technosphere" and exc["amount"]:
                keys[exc["atlas key"]] = bool(exc.get("atlas proxy")) or exc.get("atlas code") in screening
    return {
        dataset: {
            "screening_share": sum(keys.values()) / len(keys) if keys else 0.0,
            "screening_inputs": sum(keys.values()),
            "relevant_inputs": len(keys),
            "screening_definition": "direct-nonzero-technosphere-keys-v1",
        }
        for dataset, keys in inputs.items()
    }


def _dataset_entry(d: Dataset) -> dict:
    version, version_source = _dataset_version(d)
    allocation = {
        "method": d.allocation.get("method", "mass"),
        "source": d.allocation_source,
        "rule": d.rule,
        "reason": d.reason,
        "follows_hierarchy": d.finding is None,
        "shares": {k: _number(v) for k, v in sorted(d.shares.items())},
    }
    if d.finding:
        allocation["finding"] = d.finding
    return {
        "id": d.data["id"],
        "path": d.path,
        "basis": d.data.get("basis", "1 h of operation"),
        "version": version,
        "version_source": version_source,
        "methodology_version": str(d.data.get("methodology_version") or METHODOLOGY_VERSION),
        "methodology_version_source": "dataset" if d.data.get("methodology_version") else "build",
        "system_model": d.data.get("system_model"),
        "content_sha256": d.sha256 or _content_sha256(d.data),
        "review": _review(d.data.get("review")),
        "valid_until": d.data.get("valid_until"),
        "superseded_by": d.successor,
        "deprecated": d.successor is not None,
        "allocation": allocation,
        "data_status": _data_status(d.data),
        "data_quality": d.data_quality,
        "documentation": {k: d.data[k] for k in DOCUMENTATION if d.data.get(k)},
        "generator": (d.data.get("provenance") or {}).get("generator", ""),
    }


def _write_json(path: Path, data: Any) -> None:
    path.write_text(json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _dataset_version(dataset: Dataset) -> tuple[str, str]:
    """A dataset's semantic version and where it comes from: its own ``version`` (read once
    core adds the field; core's schema refuses it today), else the initial 0.1.0
    (docs/governance.md)."""
    if dataset.data.get("version"):
        return str(dataset.data["version"]), "dataset"
    return "0.1.0", "initial"


def _content_sha256(data: dict) -> str:
    return hashlib.sha256(json.dumps(data, sort_keys=True, ensure_ascii=False, default=str).encode("utf-8")).hexdigest()


def quality_network(unlinked: tuple, products: reg.Registry, db_name: str, commit: str | None, version: str, model: str, public: bool, library: Path, open_site: set[str], hierarchy: rg.Hierarchy, crosswalk: dict) -> dict[str, lci_results.Node]:
    """ADR 0076: the network that weights the data quality ratings of a build whose background is only
    named: the same processes, markets and system model (*unlinked*, copies no build has linked yet)
    linked to the open background (ADR 0052), in memory. Nothing of it is exported but the ratings and
    the shares they are weighted by. An input without an open target is a gap there, as in the open
    variant, and the ratings that reach it say so. Faults of the open background are the open
    variant's to fail on (a partial library without the processes lci/open names builds its default
    variant): an activity they leave out links nothing, and a link to a missing one is a NetworkError."""
    processes, mappings, markets, open_activities = unlinked
    linked = build_activities(processes, mappings, products, db_name, commit, version, Report(), model, [], markets, public, library, "open", open_activities, open_site, hierarchy)
    activities = [*linked.activities, *linked.proxies, *linked.markets, *linked.open_activities]
    for activity in activities:
        for exchange in activity.exchanges:
            try:
                lci_flows.to_open([exchange], crosswalk, activity.row["code"])
            except lci_flows.FlowError:
                pass  # not in the crosswalk, so the method has no factor for it either: no weight
    return lci_results.network(activities, db_name)


def build(library: Path, out: Path, version: str, commit: str | None = None, mappings_path: Path | None = None, public: bool = False, system_model: str | None = None, previous: Path | None = None, background: str | None = None) -> Report:
    report = Report()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.+_-]*", version):
        report.error("--version", f"{version!r}: letters, digits and . + _ - only")
        return report
    if previous is not None and previous.resolve() in (out.resolve(), (out / "lci").resolve()):
        report.error("--previous", "must not be the output folder (its lci/ is replaced)")
        return report
    mappings_path = mappings_path or (library / "lci" / "mappings.yaml")
    if not mappings_path.is_file():
        mappings_path = _base_dir("lci") / "mappings.yaml"
    try:
        mappings = load_mappings(mappings_path)
    except BuildError as failure:
        report.errors.append(str(failure))
        return report
    # ADR 0052: the open background activities beside the mappings, checked in every build
    open_activities, open_site, problems = load_open_background(mappings_path.parent / "open", mappings)
    for message in problems:
        report.errors.append(f"{mappings_path.parent.name}/{message}" if message.startswith("open/") else message)
    # ADR 0060: the crosswalk to the open flow list (FEDEFL) and the method keyed by it, checked in every build
    flows_base = mappings_path.parent if (mappings_path.parent / "flows").is_dir() else _base_dir("lci")
    crosswalk, problems = lci_flows.load_crosswalk(flows_base / "flows" / "fedefl-crosswalk.yaml", _base_dir("schemas") / "lci-flow-crosswalk.schema.json")
    # the first is the IPCC AR6 method, the only one of the results table (ADR 0066)
    methods, more = lci_flows.load_methods(flows_base / "methods", _base_dir("schemas") / "lci-method.schema.json")
    report.errors.extend(f"lci/flows/{m}" for m in problems)
    report.errors.extend(f"lci/methods/{m}" for m in more)
    if report.errors:
        return report
    # ADR 0074: the cumulative energy demand, from the energy factors of the open background
    energy_factors = next(p for p in (flows_base / lci_flows.ENERGY_FACTORS, _base_dir("lci") / lci_flows.ENERGY_FACTORS) if p.is_file())
    energy, problems = lci_flows.load_energy_method(energy_factors, crosswalk)
    if energy is None:
        report.errors.extend(f"lci/open/sources/{m}" for m in problems)
        return report
    methods.append(energy)
    method = methods[0]
    foreign = frozenset() if mappings_path.resolve().parent == (library / "lci").resolve() else frozenset(mappings["exchanges"])
    merge_process_mappings(library, mappings, report)
    if report.errors:
        return report
    registry_path = library / "chemicals" / "chemicals.yaml"
    if not registry_path.is_file():
        report.error(str(registry_path), "missing chemical registry")
        return report
    data = _yaml(registry_path) or {}
    schema = json.loads((_base_dir("schemas") / "chemicals.schema.json").read_text(encoding="utf-8"))
    problems = [f"{'/'.join(map(str, e.absolute_path)) or '(root)'}: {e.message}" for e in Draft202012Validator(schema).iter_errors(data)]
    for message in problems or reg.check(reg.load(data)):
        report.error("chemicals/chemicals.yaml", message)
    if report.errors:
        return report
    products = reg.load(data)
    families_path = library / "taxonomy" / "families.yaml"
    taxonomy = reg.load_families(families_path if families_path.is_file() else _base_dir("schemas").parent / "taxonomy" / "families.yaml")
    benchmarks, problems = bm.load(library / "benchmarks", _base_dir("schemas") / "benchmarks.schema.json", taxonomy)
    for message in problems:
        report.errors.append(message)
    # ADR 0059: the region hierarchy beside the mappings, else the kit's
    regions_path = mappings_path.parent / "regions.yaml"
    try:
        hierarchy = rg.load(regions_path) if regions_path.is_file() else rg.default()
    except ValueError as failure:
        report.errors.append(str(failure))
        return report
    markets, problems = mk.load(library / "markets", _base_dir("schemas") / "markets.schema.json", products, library, hierarchy)
    for message in problems:
        report.errors.append(message)
    if report.errors:
        return report
    background_check, problems = check_mappings.status(mappings, mappings_path.parent / "mapping-checks", _base_dir("schemas") / "lci-mapping-check.schema.json")
    for message in problems:
        report.errors.append(message)
    if report.errors:
        return report
    model = system_model or mappings["system_model"]
    if model not in SYSTEM_MODELS:
        report.error("--system-model", f"{model!r} is not one of {', '.join(SYSTEM_MODELS)}")
        return report
    if background is not None and background not in BACKGROUNDS:
        report.error("--background", f"{background!r} is not one of {', '.join(BACKGROUNDS)}")
        return report
    if background == "open" and model != mappings["system_model"]:
        report.error("--background", f"the open background variant is built with the {mappings['system_model']} system model only, not {model} (ADR 0052): build them separately")
        return report

    own_repo = _git(library, "rev-parse", "--show-toplevel") == str(library)
    if commit is None and own_repo:
        commit = _git(library, "rev-parse", "HEAD")
    dirty = bool(_git(library, "status", "--porcelain")) if own_repo else None

    processes = _discover(library, report, mappings, public, products)
    check_overrides(library, processes, mappings, set(products.chemicals), report, public, foreign)
    check_system_models(processes, model, report)
    resolve_successors(processes, report)
    # the default model's database carries the plain name; a variant is labelled in its name
    db_name = f"cheme-as-code-atlas-{version}" if model == mappings["system_model"] else f"cheme-as-code-atlas-{version}-{model}"
    if background:
        db_name += f"-{background}"  # ADR 0052: a labelled variant, never mixed with the default database
    default = model == mappings["system_model"] and background is None
    excluded: list[dict] = []
    # ADR 0076: taken before the build links (and penalises) them, for quality_network
    unlinked = None if background == "open" else copy.deepcopy((processes, profile(mappings, model), markets, open_activities))
    built = build_activities(processes, profile(mappings, model), products, db_name, commit, version, report, model, excluded, markets, public, library,
                             background, open_activities, open_site, hierarchy)
    activities, proxies, by_process = built.activities, built.proxies, built.by_process
    checks = {d.path: property_checks(p, d, products, mappings, report) for p in processes for d in p.datasets}
    kpis = benchmark_results(processes, benchmarks, public, report)
    cutoffs = cutoff_results(processes, report)
    if report.errors:
        return report
    if not activities:
        report.warn(str(library), "no process has an LCI dataset (processes/<id>/lca/dataset.yaml or lca/datasets/*.yaml)")
    flow_list = f"fedefl-{crosswalk['to']['version']}" if background == "open" else DEFAULT_BIOSPHERE
    if background == "open":
        # ADR 0060: every elementary exchange under its FEDEFL identity, the biosphere3 UUID kept beside it
        for activity in [*activities, *proxies, *built.markets, *built.open_activities]:
            try:
                lci_flows.to_open(activity.exchanges, crosswalk, activity.row["code"])
            except lci_flows.FlowError as failure:
                report.errors.append(str(failure))
        if report.errors:
            return report
    exported = [e for a in [*activities, *proxies, *built.markets, *built.open_activities] for e in a.exchanges]
    input_output = input_output_links([*activities, *proxies, *built.markets, *built.open_activities], built.open_activities) if background == "open" else None
    flow_rows = lci_flows.flow_table(crosswalk, *methods)
    tables = {"elementary flows": lci_flows.sheet_rows(lci_flows.FLOW_COLUMNS, flow_rows, (
        "ADR 0060: the crosswalk of the library's elementary flows, biosphere3 to the US EPA Federal LCA Commons Elementary Flow List (FEDEFL "
        f"{crosswalk['to']['version']}, MIT); factor = FEDEFL units per biosphere3 unit. Rows of the list atlas-* are the library's own flows, where FEDEFL has none (ADR 0075). "
        + ("This open variant exports the FEDEFL flows; install() creates them as its biosphere database." if background == "open" else
           "This database exports the biosphere3 flows; the open variant (-open) exports the FEDEFL ones.")
    ))}
    method_rows = [r for m in methods for r in lci_flows.method_table(crosswalk, m)] if background == "open" else []
    climate_rows = [r for r in lci_flows.method_table(crosswalk, method) if r["indicator"] in method["indicators"]]
    if background == "open":
        tables["method"] = lci_flows.sheet_rows(lci_flows.METHOD_COLUMNS, method_rows, (
            f"ADR 0060, ADR 0074: {'; '.join(m['title'] for m in methods)}, keyed by the FEDEFL flows of this database, for install() to create as Brightway methods. "
            "Characterisation factors with their source, not impact results (ADR 0015)."
        ))

    lci = out / "lci"
    if lci.exists():
        shutil.rmtree(lci)
    lci.mkdir(parents=True)
    xlsx_name = f"{db_name}.xlsx"
    preliminary_note = (
        f"PRELIMINARY: {len(report.gaps)} exchange(s) of {len({g['process'] for g in report.gaps})} process(es) have no mapping yet: "
        "exported unlinked, without a background link (column atlas gap, lci/gaps.json); those activities are marked atlas preliminary. "
        "install() refuses the database until they are mapped."
    )
    caveat_list = [OPEN_CAVEAT, *CAVEATS[1:]] if background == "open" else list(CAVEATS)
    install_line = (
        "Import: pip install the helper (process-library python/, package cheme-as-code-lci), then cheme_as_code_lci.install(path, location=<site country>): "
        "no background database; it creates the FEDEFL flows and the methods of this workbook (IPCC AR6 GWP, TRACI 2.2 particulate matter, cumulative energy demand) (ADR 0052, ADR 0060, ADR 0074)."
        if background == "open" else
        "Import: pip install the helper (process-library python/, package cheme-as-code-lci), then cheme_as_code_lci.install(path, background=<your ecoinvent database>, location=<site country>)."
    )
    about = [
        f"ChemE-as-Code Process Atlas: LCI foreground database {db_name}.",
        "Brightway 2.5 (bw2io ExcelImporter) format. This sheet is skipped by the importer (A1 = skip).",
        install_line,
        f"Library commit: {commit or 'unknown'}. Mappings: lci/mappings.yaml. Details per process: datapackage.json.",
        f"System model: {SYSTEM_MODELS[model]} ({METHODOLOGY_DOCUMENT}, methodology {METHODOLOGY_VERSION}).",
        *caveat_list,
        *([preliminary_note] if report.gaps else []),
    ]
    database_meta = {
        "format": "ChemE-as-Code Process Atlas LCI (bw2io Excel)",
        "atlas version": version,
        "atlas library commit": commit or "unknown",
        "atlas default background": "" if background == "open" else DEFAULT_BACKGROUND,
        "atlas default site location": mappings["default_site_location"],
        "atlas system model": model,
        "atlas methodology version": METHODOLOGY_VERSION,
        # ADR 0059: the region hierarchy (code -> parent) the installer walks for every regional fallback
        "atlas regions": hierarchy.to_json(),
        **({"atlas background profile": background, "atlas flow list": flow_list} if background else {}),
    }
    write_workbook(lci / xlsx_name, db_name, database_meta, activities, proxies, about, built.markets, built.open_activities, tables)
    # the other exchange formats (process-library#51): written from the same activities
    try:
        formats = export_formats.write_formats(
            lci, db_name, multi_output_datasets(processes, activities, products), built.markets, [*proxies, *built.open_activities], model, default,
            mappings["default_site_location"], database_meta, about[:1] + about[3:5], caveat_list,
            extra={"elementary_flows": flow_rows, **({"method": method_rows} if background == "open" else {})},
            lcia=[lci_flows.method_meta(m) for m in methods] if background == "open" else None,
        )
    except export_formats.FormatError as failure:
        report.errors.append(str(failure))
        return report
    workbook_format = {"name": xlsx_name, "format": "bw2io ExcelImporter workbook", "format_version": "bw2io 0.9 Excel layout", "mediatype": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"}
    # ADR 0065: EcoSpold2, both variants; ADR 0066: the LCIA results table, the open variant (written below, after the datapackage's activities)
    ecospold2_name = f"{db_name}-ecospold2.zip"
    formats.append({"name": ecospold2_name, "format": export_ecospold2.ECOSPOLD2_FORMAT, "format_version": export_ecospold2.ECOSPOLD2_FORMAT_VERSION, "mediatype": "application/zip"})
    results_name = f"{db_name}-lcia-results.csv" if background == "open" else None
    if results_name:
        formats.append({
            "name": results_name, "format": lci_results.RESULTS_FORMAT, "format_version": lci_results.RESULTS_SCHEMA, "mediatype": "text/csv",
            "method": f"{method['title']} (lci/methods/ipcc-ar6-gwp.yaml, ADR 0060)", "columns": list(lci_results.RESULT_COLUMNS),
            "description": "Cradle-to-gate results per exported activity, computed by the build from this database and the library's method (ADR 0066); computed results, not data of an entry (ADR 0015).",
        })

    def activity_list(rows: list[dict]) -> list[dict]:
        return [{"code": r["code"], "name": r["name"], "reference_product": r["reference product"], "unit": r["unit"], "location": r["location"], **({"chemical": r["chemical"], "grade": r["grade"]} if "chemical" in r else {}), **({"state": r["state"]} if r.get("state") else {}), **({"carrier": r["carrier"]} if r.get("carrier") else {}), **({"superseded_by": r["superseded_by"]} if r.get("superseded_by") else {})} for r in rows]

    screening_shares = _screening_shares(built)
    process_entries = []
    for process in processes:
        first = process.datasets[0]
        process_entries.append(
            {
                "id": process.pid,
                "title": process.manifest.get("title", process.pid),
                "maturity": process.manifest.get("maturity"),
                "validation": (process.manifest.get("validation") or {}).get("status"),
                "factors_status": _factors_status(process.factors),
                "functional_unit": _functional_unit(process.study),
                "allocation": {"method": first.allocation.get("method", "mass"), "source": first.allocation_source, "rule": first.rule},
                "datasets": [{**_dataset_entry(d), **screening_shares[process.pid, d.data["id"]],
                              "property_checks": checks.get(d.path, []), "benchmarks": kpis.get(d.path, []), **({"cutoff": cutoffs[d.path]} if d.path in cutoffs else {})} for d in process.datasets],
                "activities": activity_list(by_process.get(process.pid, [])),
            }
        )
    variant_caveats = [] if model == "cutoff" else [
        (
            f"This is the {model} variant ({db_name}), not the default cut-off database: it contains avoided-burden credits "
            "(lci/mappings.yaml substitution). Do not mix it with the cut-off database in one study."
        )
    ]
    if background == "open":
        variant_caveats.append(
            f"This is the open background variant ({db_name}), not the default database: install it without a background database "
            f"and never mix it with the default one in one study. {report.open_gaps} exchange(s) have no open target yet (lci/gaps.json open)."
        )
    if built.markets:
        variant_caveats.append(
            "Markets (code market:*) without route shares mix the Atlas's own producers of a product, not the region's actual production; most of their "
            "distances and losses are ASSUMED screening values (datapackage.json markets, docs/markets.md)."
        )
    mixes = [e for e in built.market_entries if e["status"] == "exported" and (e.get("coverage") or {}).get("statistic")]
    if mixes:
        uncovered = [e["code"] for e in mixes if e["coverage"]["gap"] > 0 or e["coverage"]["proxy"] > 0]
        variant_caveats.append(
            f"PRODUCTION MIXES: {len(mixes)} market(s) weight the region's routes by shares from an open statistic (ADR 0047; datapackage.json "
            "markets[].coverage: the share covered by Atlas processes, by proxies and by gaps). A route without an Atlas process is linked to a "
            "proxy (an estimate) or exported unlinked (a gap): it is never renormalised over the other routes, so a gap counts no burden"
            + (f": {', '.join(uncovered)}." if uncovered else ".")
            + " A supplier is the Atlas design as built, not a plant of the region."
        )
    gaps_by_process: dict[str, list[dict]] = {}
    for gap in report.gaps:
        gaps_by_process.setdefault(gap["process"], []).append({k: v for k, v in gap.items() if k != "process"})
    estimates_by_process: dict[str, list[dict]] = {}
    for found in report.estimates:
        estimates_by_process.setdefault(found["process"], []).append({k: v for k, v in found.items() if k != "process"})
    for entry in process_entries:
        entry["gaps"] = gaps_by_process.get(entry["id"], [])
        entry["gap_count"] = len(entry["gaps"])
        entry["preliminary"] = bool(entry["gaps"])
        # ADR 0039: exchanges linked to an estimate proxy, a fact beside the gaps (install() links them)
        entry["estimates"] = estimates_by_process.get(entry["id"], [])
        entry["estimate_count"] = len(entry["estimates"])
        entry["estimated"] = bool(entry["estimates"])
    preliminary = sorted(gaps_by_process)
    if report.gaps:
        variant_caveats.append(
            f"PRELIMINARY: {len(report.gaps)} exchange(s) of {len(gaps_by_process)} process(es) are mapping gaps "
            f"(lci/gaps.json): exported unlinked, without a background link (column atlas gap), so they count no burden and these processes' inventories "
            f"are incomplete: {', '.join(preliminary)}. An activity that links one of them inherits that. install() refuses the database until they are mapped."
        )
    if report.estimates:
        variant_caveats.append(
            f"ESTIMATED: {len(report.estimates)} exchange(s) of {len(estimates_by_process)} process(es) link to an estimate proxy (ADR 0039; column "
            f"atlas estimate, datapackage.json processes[].estimates): their supply chain is estimated from other products, not modelled, and their "
            f"technological pedigree is raised: {', '.join(sorted(estimates_by_process))}."
        )
    findings = [f"{d.path}: {d.finding}" for p in processes for d in p.datasets if d.finding]
    datapackage = {
        "schema": DATAPACKAGE_SCHEMA,
        "name": db_name,
        "version": version,
        "citation": {"text": lci_activities.database_citation(version), "authors": list(lci_activities.CITATION_AUTHORS), "doi": None},
        "system_model": {
            "id": model,
            "label": SYSTEM_MODELS[model],
            "default": default,
            "methodology": {"document": METHODOLOGY_DOCUMENT, "version": METHODOLOGY_VERSION},
            "excluded": excluded,
            "allocation_findings": findings,
        },
        "governance": {"document": "docs/governance.md", "versioning": "semantic: database release and every dataset"},
        "format": "bw2io ExcelImporter workbook",
        "library": {"commit": commit, "dirty": dirty},
        "brightway": {"database": db_name, "default_background": None if background == "open" else DEFAULT_BACKGROUND, "default_biosphere": flow_list, "default_site_location": mappings["default_site_location"], "background_check": background_check},
        "resources": [{"path": f["name"], **{k: v for k, v in f.items() if k != "name"}} for f in (workbook_format, *formats)],
        "processes": process_entries,
        "proxies": activity_list([p.row for p in proxies]),
        "markets": built.market_entries,
        "atlas_links": built.links,
        "regions": regional_summary(built.links, hierarchy),
        "caveats": [*caveat_list, *variant_caveats],
    }
    # ADR 0060: the flow list of this build, the crosswalk to the other one, and (open variant) the method it carries
    datapackage["elementary_flows"] = {
        "list": flow_list, "decision": "docs/adr/0060-an-open-elementary-flow-list-and-method-for-the-open-background.md",
        "crosswalk": lci_flows.crosswalk_meta(crosswalk), **({"method": lci_flows.method_meta(method), "methods": [lci_flows.method_meta(m) for m in methods]} if background == "open" else {}),
        "flows": lci_flows.used_flows(exported, crosswalk, background == "open"),
    }
    if background == "open":
        # ADR 0052: the profile, its open activities with their data quality, and what still has no target
        datapackage["background"] = {
            "profile": background, "label": BACKGROUNDS[background], "decision": "docs/adr/0052-open-background-profile-as-a-build-variant.md",
            "open_activities": [{**activity_list([a.row])[0], "data_quality": a.row["data_quality"], "file": a.row["file"]} for a in built.open_activities],
            "gap_count": report.open_gaps, "missing_targets": dict(sorted(report.open_missing.items())),
            "input_output": input_output,
        }
    # per activity, what its Atlas page shows (website#37): scripts/lci_activities.py
    datapackage["activities"] = lci_activities.entries(
        activities, proxies, processes, products, taxonomy, db_name, model, SYSTEM_MODELS[model], datapackage["resources"], library, version, mappings["default_site_location"],
        markets=built.markets, market_entries=built.market_entries, default=default, open_activities=built.open_activities,
        variant=model + ("-open" if background == "open" else ""),
    )
    datapackage["pedigree_indicators"] = list(lci_activities.PEDIGREE_INDICATORS)
    # ADR 0065, ADR 0066: the EcoSpold2 archive and the open variant's results, from the network the installer would link
    every_activity = [*activities, *proxies, *built.markets, *built.open_activities]
    try:
        nodes = lci_results.network(every_activity, db_name)
        io_codes = {a.row["code"] for a in built.open_activities if a.row.get("input_output")}
        activity_facts = lci_results.facts(datapackage["activities"], {p.pid: p.manifest for p in processes}, built.market_entries, io_codes)
        citation = lci_activities.database_citation(version)
        readme = [
            "Open background variant (ADR 0052): every input links inside the archive; elementary flows are biosphere3 flows (the FEDEFL flows of the open variant, back through lci/flows/fedefl-crosswalk.yaml, ADR 0060)."
            if background == "open" else
            "Default variant: the background inputs are NAMED (ecoinvent 3.11 cut-off's activity, reference product and location in the comment), NOT LINKED (no activityLinkId): map them to your own ecoinvent in your tool. "
            "A tool that drops inputs without a link (bw2io's EcoSpold2 importer does, and then reports none unlinked) gives silently low results: do not import this variant with plain bw2io; "
            "use the Brightway installer (cheme_as_code_lci.install, which links them) or the open variant. "
            "An input your background models as a waste treatment must be mapped to the waste flow as an output (the installer flips its sign).",
            "Plain bw2io (SingleOutputEcospold2Importer) reads the open variant only: unzip this archive first, point the importer at the datasets/ folder and have biosphere3 in the project (bw2io.create_default_biosphere3()).",
            f"System model: {SYSTEM_MODELS[model]}; methodology {METHODOLOGY_VERSION}; library commit {commit or 'unknown'}.",
        ]
        variant = model + ("-open" if background == "open" else "")  # also passed to lci_activities.entries above
        export_formats.write_zip(lci / ecospold2_name, export_ecospold2.build_ecospold2(nodes, activity_facts, db_name, version, variant, background == "open", crosswalk, citation, readme))
        # ADR 0076: every activity's data quality rating over its supply chain, weighted by GWP100 shares
        weighing = nodes if unlinked is None else quality_network(unlinked, products, db_name, commit, version, model, public, library, open_site, hierarchy, crosswalk)
        ratings = {f"{p.pid}:{d.data['id']}:{e['key']}": d.data_quality for p in processes for d in p.datasets for e in d.data["exchanges"] if e["type"] == "product"}
        result = lci_results.scores(weighing, climate_rows, mappings["default_site_location"])
        quality = lci_results.supply_chain_quality(weighing, result, lci_results.own_ratings(weighing, ratings), "own" if unlinked is None else "open")
        for code, own in lci_results.own_ratings({c: n for c, n in nodes.items() if c not in quality}, ratings).items():
            quality[code] = lci_results.unrated_quality(own)
        for entry in datapackage["activities"]:
            entry["supply_chain_quality"] = quality[entry["code"]]
        if results_name:
            lci_results.write_results(lci / results_name, lci_results.results_rows(result, nodes, activity_facts, method, quality))
    except (lci_results.NetworkError, export_ecospold2.EcoSpoldError) as failure:
        report.errors.append(str(failure))
        return report
    _write_json(lci / "datapackage.json", datapackage)
    # the stored report of the benchmark comparison (docs/benchmarks.md), allocated values included
    rows = [{"process": e["id"], "dataset": d["id"], **k} for e in process_entries for d in e["datasets"] for k in d["benchmarks"]]
    _write_json(lci / "benchmarks.json", bm.report(rows, "public" if public else "preview", {"commit": commit, "dirty": dirty}))
    # the mapping gaps (ADR 0022, ADR 0026): what to map before a process stops being preliminary
    gaps = {"schema": GAPS_SCHEMA, "version": version, "database": db_name, "library_commit": commit, "count": len(report.gaps), "preliminary": preliminary, "processes": gaps_by_process}
    if background == "open":
        # ADR 0052: the exchanges without an open target (datasets' gaps of link open, and markets'), and the entries that lack one;
        # count is every exchange exported unlinked, the markets' too (processes lists the datasets' only)
        gaps["count"] += len(report.open_other)
        gaps["open"] = {
            "count": report.open_gaps, "dataset_exchanges": sum(1 for g in report.gaps if g["link"] == "open"), "market_exchanges": len(report.open_other),
            # the gaps the default build has too (no mapping, no biosphere identity), counted apart
            "mapping_gaps": sum(1 for g in report.gaps if g["link"] != "open"),
            # per entry, the exchanges it leaves unlinked: one exchange may lack several entries (so the sum exceeds count), and one
            # whose dataset links the background by name (link.activity) lacks none
            "missing_targets": dict(sorted(report.open_missing.items())), "markets": report.open_other,
        }
    _write_json(lci / "gaps.json", gaps)

    reports = []
    if previous is not None:
        try:
            changes = change_report(previous, datapackage, lci / xlsx_name)
        except BuildError as failure:
            report.errors.append(str(failure))
            return report
        _write_json(lci / "changes.json", changes)
        (lci / "CHANGES.md").write_text(changes_markdown(changes), encoding="utf-8")
        reports = ["changes.json", "CHANGES.md"]

    file_formats = {f["name"]: {k: v for k, v in f.items() if k in ("format", "format_version")} for f in (workbook_format, *formats)}
    file_formats["datapackage.json"] = {"format": "Atlas LCI datapackage", "format_version": DATAPACKAGE_SCHEMA}
    file_formats["benchmarks.json"] = {"format": "Atlas benchmark report", "format_version": bm.REPORT_SCHEMA}
    file_formats["gaps.json"] = {"format": "Atlas LCI mapping gaps", "format_version": GAPS_SCHEMA}
    file_formats.update({name: {"format": "Atlas LCI change report", "format_version": CHANGES_SCHEMA} for name in reports})
    caveats = [*caveat_list, *variant_caveats]
    if background_check["status"] != "verified" and background != "open":
        detail = background_check.get("note") or f"{background_check['unmatched']} name(s) did not match {background_check['background']['database']} {background_check['background']['version']}"
        caveats.append(f"Background names (lci/mappings.yaml): {background_check['status']}, {detail} (datapackage.json brightway.background_check).")
    for entry in process_entries:
        if entry["factors_status"] == "placeholder":
            caveats.append(f"{entry['id']}: the study's characterisation factors are placeholders (example: true); the LCI carries no factors, but its plantcode results are not meaningful numbers.")
    coverage = {e["code"]: e["coverage"] for e in built.market_entries if (e.get("coverage") or {}).get("statistic")}
    index = {
        "schema": INDEX_SCHEMA,
        "version": version,
        "database": db_name,
        "library_commit": commit,
        "files": [
            {"name": name, "path": f"lci/{name}", "bytes": (lci / name).stat().st_size, "sha256": _sha256(lci / name), **file_formats.get(name, {})}
            for name in (xlsx_name, *(f["name"] for f in formats), "datapackage.json", "benchmarks.json", "gaps.json", *reports)
        ],
        "system_model": model,
        **({"background": background, "open_activities": [a.row["code"] for a in built.open_activities], "open_gaps": report.open_gaps,
            "input_output_exchanges": input_output["exchanges"]} if background else {}),
        "methodology_version": METHODOLOGY_VERSION,
        "processes": {e["id"]: [{"code": a["code"], "name": a["name"], "reference_product": a["reference_product"], "unit": a["unit"], **({"preliminary": True} if e["preliminary"] else {}), **({"estimated": True} if e["estimated"] else {})} for a in e["activities"]] for e in process_entries},
        "markets": [
            {
                "code": m.row["code"], "name": m.row["name"], "reference_product": m.row["reference product"], "unit": m.row["unit"], "location": m.row["location"],
                # ADR 0047: a production mix with route shares, and what covers them
                **({"coverage": {k: coverage[m.row["code"]][k] for k in mk.COVERED_BY}} if coverage.get(m.row["code"]) else {}),
                **({"preliminary": True} if m.metadata.get("atlas gaps") else {}),
            }
            for m in built.markets
        ],
        "gaps": {pid: len(found) for pid, found in gaps_by_process.items()},
        "preliminary": preliminary,
        # ADR 0039: the processes with exchanges linked to an estimate proxy, and how many
        "estimates": {pid: len(found) for pid, found in sorted(estimates_by_process.items())},
        "estimated": sorted(estimates_by_process),
        "caveats": caveats,
    }
    _write_json(lci / "index.json", index)
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--library", type=Path, required=True, help="library root (holds processes/ and chemicals/)")
    parser.add_argument("--out", type=Path, required=True, help="output directory; <out>/lci/ is replaced")
    parser.add_argument("--version", default="dev", help="database version, part of its name and file name (default: dev)")
    parser.add_argument("--commit", help="library commit to record (default: git HEAD of --library)")
    parser.add_argument("--mappings", type=Path, help="lci/mappings.yaml (default: <library>/lci/, else the process library's own)")
    parser.add_argument("--strict", action="store_true", help="fail on warnings too")
    parser.add_argument("--public", action="store_true", help="published processes only (publication.status: public)")
    parser.add_argument("--system-model", choices=sorted(SYSTEM_MODELS), help="default: the mappings' system_model (cutoff); substitution builds the labelled variant")
    parser.add_argument("--previous", type=Path, help="an earlier build (folder with lci/): write lci/changes.json and lci/CHANGES.md")
    parser.add_argument("--background", choices=sorted(BACKGROUNDS), help="open: build the open background variant <name>-open (ADR 0052); default: link the background by name at install")
    args = parser.parse_args(argv)

    report = build(
        args.library.resolve(), args.out.resolve(), args.version, args.commit, args.mappings.resolve() if args.mappings else None, args.public,
        args.system_model, args.previous.resolve() if args.previous else None, args.background,
    )
    for gap in report.gaps:
        print(f"gap: {gap['process']}: {gap['path']} {gap['key']}: {gap['reason']}", file=sys.stderr)
    for message in report.warnings:
        print(f"warning: {message}", file=sys.stderr)
    for message in report.errors:
        print(f"error: {message}", file=sys.stderr)
    # ADR 0052: in the open variant an exchange without an open target fails --strict (other gaps do not, ADR 0026)
    failed = bool(report.errors or (args.strict and (report.strict_failures or (args.background and report.open_gaps))))
    if not failed:
        index = json.loads((args.out / "lci" / "index.json").read_text(encoding="utf-8"))
        count = sum(len(v) for v in index["processes"].values())
        markets = len(index.get("markets", []))
        print(f"lci: {count} activit{'y' if count == 1 else 'ies'} from {len(index['processes'])} process(es), {markets} market(s) -> {args.out / 'lci'}")
        if report.gaps:
            if args.background:
                print(f"lci: {len(report.gaps) + len(report.open_other)} gap(s), mapping and open, in {len(index['gaps'])} preliminary process(es) "
                      f"and {len({g['activity'] for g in report.open_other})} market(s), exported unlinked -> {args.out / 'lci' / 'gaps.json'}")
            else:
                print(f"lci: {len(report.gaps)} mapping gap(s) in {len(index['gaps'])} preliminary process(es), exported unlinked -> {args.out / 'lci' / 'gaps.json'}")
        if report.declared_zeros:
            print(f"lci: {len(report.declared_zeros)} declared zero(s) without a flow identity or mapping, not exported and not counted as gaps (advisories, ADR 0053)")
        if args.background:
            missing = ", ".join(f"{tid} ({n})" for tid, n in sorted(report.open_missing.items()))
            mapping = sum(1 for g in report.gaps if g["link"] != "open")
            print(
                f"lci: {args.background} background: {report.open_gaps} exchange(s) without an open target ({report.open_gaps - len(report.open_other)} of datasets, "
                f"{len(report.open_other)} of markets), apart from the {mapping} mapping gap(s) the default build has too; {len(index.get('open_activities', []))} open "
                f"activities; entries without a target (exchanges per entry; one exchange may lack several): {missing or 'none'}; "
                f"{index.get('input_output_exchanges', 0)} exchange(s) linked to an input-output estimate (low resolution, ADR 0062)"
            )
        mixes = [m for m in index.get("markets", []) if m.get("coverage")]
        if mixes:
            products = len({m["code"].split(":")[1] for m in mixes})
            partial = [m for m in mixes if m["coverage"]["atlas"] < 1 - mk.SHARE_TOLERANCE]
            print(
                f"lci: {len(mixes)} production mix(es) with route shares for {products} product(s); {len(partial)} not fully covered by Atlas processes "
                f"(proxies or gaps, datapackage.json markets[].coverage)"
            )
    elif args.background and args.strict and report.open_gaps and not report.errors:
        print(f"error: {report.open_gaps} exchange(s) have no open target (--strict, ADR 0052): lci/gaps.json open", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
