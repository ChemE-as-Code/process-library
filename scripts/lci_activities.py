"""Per-activity documentation for ``datapackage.json`` (``activities``): what a dataset page of
the Atlas (``/lci/<code>/``, ChemE-as-Code/website#37) shows, so the site renders it without any
LCI logic of its own.

Every entry describes one exported activity as it is in the workbook: the allocated,
single-output activity per 1 unit of its reference product. It carries

- identity: ``code`` (stable), the dataset's UUID and version (no activity UUID: the
  library does not assign one), the process and dataset it comes from;
- ``header``: geography, time period, technology (level), production volume and classification
  (the dataset's own, else ISIC from the process's families in
  ``taxonomy/families.yaml`` and CPC/HS and CAS from the chemical registry, each with its source);
- ``allocation``: method, rule, source, reason, this product's share and any finding;
- ``exchanges``: every exported exchange with its amount per reference unit, unit, provenance
  (given, calculated, assumed), source text, pedigree scores and the lognormal they imply, the
  background link target by name (database, name, reference product, location, location rule),
  Atlas-internal links by code, for elementary flows the biosphere3 UUID and compartment, and
  ``streams``: the flowsheet streams the dataset derives the exchange from (only ids the process's
  flowsheet has, not the material items or other exchanges a dataset's ``streams`` may also name;
  one exchange can come from several streams, and its amount is allocated and per reference unit);
- ``used_by``: the activities of the database that link to this one;
- for a market (``kind: market``, ``markets/``, docs/markets.md): its suppliers and shares,
  transport and losses as exchanges with the status (cited, calculated, assumed) and source of
  each, and ``market`` with the datapackage's ``markets`` entry (layer, gross, facts, what is not
  exported, consumption); Atlas inputs link to markets by their ``market:<product>:<region>`` code
  (``atlas_alternative``), with the plant behind it as ``atlas_plant``;
- ``closure``: ``status: assessed`` with the dataset's mass, element and energy balance as
  ``lca/manifest.json`` records it (``balance``), or ``status: not-assessed`` with the
  reason;
- ``citation`` (the Process Atlas paper, in preparation, and the database version; DOI null: there
  is none yet) and ``downloads``:
  each database file of this build that holds the activity (workbook, openLCA JSON-LD,
  multifunctional JSON) and how to find it there: the code, the JSON-LD process id and member,
  or the dataset code of the unallocated form;
- ``publication``: ``public`` or ``preview`` (``publication.py``). A ``--public`` build holds
  public processes only, so every entry of it is ``public``;
- ``preliminary`` and ``gaps``: whether the activity has unlinked exchanges, and how many (ADR
  0026). Publication and completeness are separate facts: a public activity can be preliminary. A
  market is preliminary when a supplier is, or when a route of its production mix has no Atlas
  process and is exported unlinked (``gaps`` counts those routes, ADR 0047; its ``market``
  carries ``coverage``, the shares covered by Atlas processes, proxies and gaps);
- ``estimated`` and ``estimates`` (ADR 0039): whether, and how many of, the activity's exchanges
  link to an estimate proxy; each such exchange carries ``estimate`` (the proxy's code, the
  ``atlas estimate`` text and the pedigree before its penalty) and the penalised ``pedigree``. An
  estimate proxy's entry carries ``estimate`` (the chemical it stands for and its basis), is
  preliminary when a library product it names is, and public only when each of them is.

``build_lci.build`` then adds ``supply_chain_quality`` to every entry: the data quality rating over the
supply chain with the shares it is weighted by (ADR 0076, ``lci_results.supply_chain_quality``).

Dataset-level facts the page also shows (review, data quality, data status, benchmarks,
property checks, cut-off exclusions) stay where they are, in ``processes[].datasets[]``; an entry
names its dataset by ``process`` and ``dataset.id``. No entry carries an impact value: the LCI has
no characterisation factors, so placeholder factors cannot leak through it.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import yaml
from export_ecospold2 import dataset_member
from export_formats import _process_id
from publication import is_public

#: Order of the pedigree scores in a dataset's ``pedigree.scores`` (build_lci.PEDIGREE_FACTORS);
#: ``datapackage.json`` states it once (``pedigree_indicators``).
PEDIGREE_INDICATORS = ("reliability", "completeness", "temporal correlation", "geographical correlation", "further technological correlation")
#: What the per-dataset page names a database file's format by (its file name pattern).
FORMATS = {
    ".xlsx": "Brightway (bw2io ExcelImporter workbook)",
    "-olca-jsonld.zip": "openLCA JSON-LD",
    "-multifunctional.json": "Brightway multifunctional (unallocated)",
    "-ecospold2.zip": "EcoSpold 2 (ecoSpold02)",
    "-lcia-results.csv": "Atlas LCIA results (CSV)",
}
CLOSURE_SOURCE = "lca/manifest.json balance"
#: The paper the database is cited by, its authors as CITATION.cff lists them (tests check that).
CITATION_AUTHORS = ("Artur M. Schweidtmann", "Jana M. Weber")


def database_citation(version: str) -> str:
    """How to cite this database: ``datapackage.json`` ``citation``, and in each activity's."""
    return f"Cite the Process Atlas paper (in preparation, 2026), by {' and '.join(CITATION_AUTHORS)}, and the ChemE-as-Code Process Atlas LCI database version {version}."


def _format(path: str, mediatype: str | None) -> str:
    for suffix, label in FORMATS.items():
        if path.endswith(suffix):
            return label
    return mediatype or path.rsplit(".", 1)[-1]


def _identity(entry: dict) -> tuple:
    return (entry.get("name"), entry.get("reference product"), entry.get("location"), entry.get("unit"))


def _closure(library: Path, process: Any, dataset: Any) -> dict:
    """The dataset's balance from the plant's ``lca/manifest.json``, else why none."""
    if dataset.path != f"processes/{process.pid}/lca/dataset.yaml":
        return {"status": "not-assessed", "reason": "a hand-written dataset: no lca/manifest.json records its balance"}
    path = library / "processes" / process.pid / "lca" / "manifest.json"
    try:
        manifest = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    except ValueError:
        manifest = {}
    balance = manifest.get("balance") if isinstance(manifest, dict) else None
    if not isinstance(balance, dict):
        return {"status": "not-assessed", "reason": "lca/manifest.json records no balance yet (written by cheme assess lca once core writes it)"}
    if balance.get("dataset") not in (None, dataset.data["id"]):
        return {"status": "not-assessed", "reason": f"lca/manifest.json records the balance of {balance.get('dataset')}, not of this dataset"}
    return {"status": "assessed", "source": CLOSURE_SOURCE, "balance": balance}


def _classification(process: Any, dataset: Any, row: dict, products: Any, families: dict[str, dict]) -> dict:
    own = dataset.data.get("classification")
    isic = sorted({code for slug in process.manifest.get("families") or [] for code in (families.get(slug) or {}).get("isic") or []})
    chemical = products.chemicals.get(row.get("chemical") or "") or {}
    product = chemical.get("classification") or {}
    out: dict[str, Any] = {"dataset": own or None}
    if isic:
        out["isic"] = {"codes": isic, "source": "taxonomy/families.yaml (ISIC Rev.4) of the process's families"}
    if product.get("cpc") or product.get("hs"):
        out["product"] = {**{k: product[k] for k in ("cpc", "hs") if product.get(k)}, "source": f"chemicals/chemicals.yaml ({row['chemical']})"}
    return out


def _stream_ids(library: Path, pid: str) -> set[str]:
    """The ids of the streams in the process's flowsheet (none without a flowsheet)."""
    path = library / "processes" / pid / "process" / "flowsheet.yaml"
    if not path.is_file():
        return set()
    with path.open(encoding="utf-8") as handle:
        streams = (yaml.safe_load(handle) or {}).get("streams") or []
    return {s["id"] for s in streams if isinstance(s, dict) and s.get("id")}


def _exchange(entry: dict, source: dict | None, db_name: str, codes: dict[tuple, str], stream_ids: set[str] = frozenset()) -> dict:
    """One exported exchange of the workbook (*entry*) with the dataset exchange it comes from."""
    source = source or {}
    out: dict[str, Any] = {
        "key": entry.get("atlas key"),
        "title": source.get("title") or entry.get("comment") or "",
        "type": entry["type"],
        "amount": entry["amount"],
        "unit": entry["unit"],
        # core's default, as build_lci._data_status counts it
        "provenance": source.get("provenance") or "assumed",
        "source": " ".join(str(source.get("source") or "").split()),
    }
    if entry["type"] == "technosphere":
        out["direction"] = "input"
    elif entry["type"] == "biosphere":
        out["direction"] = "resource" if source.get("type") == "resource" else "emission"
    pedigree = source.get("pedigree") or {}
    if pedigree.get("scores"):
        out["pedigree"] = {"scores": list(pedigree["scores"]), "rule": pedigree.get("rule", "")}
    if entry.get("atlas estimate"):
        # linked to an estimate proxy (ADR 0039): marked, with the pedigree as exported (penalised)
        # a market's route stands on an Atlas process instead (ADR 0047): its code
        out["estimate"] = {"proxy": f"proxy:{entry['atlas proxy']}" if entry.get("atlas proxy") else entry.get("atlas code"), "text": entry["atlas estimate"]}
        exported = [int(x) for x in str(entry.get("atlas pedigree") or "").split(",") if x]
        if exported and out.get("pedigree") and exported != out["pedigree"]["scores"]:
            out["estimate"]["pedigree_before"] = out["pedigree"]["scores"]
            out["pedigree"] = {"scores": exported, "rule": f"{out['pedigree']['rule']}; technological correlation raised for the estimate proxy (ADR 0039)"}
    if entry.get("uncertainty type") == 2:
        out["uncertainty"] = {"distribution": "lognormal", "loc": entry["loc"], "scale": entry["scale"], **({"negative": True} if entry.get("negative") else {})}
    streams = [s for s in source.get("streams") or [] if s in stream_ids]
    if streams:
        out["streams"] = streams
    if entry.get("atlas carrier"):
        out["carrier"] = entry["atlas carrier"]
    if entry.get("atlas gap"):
        out["gap"] = entry["atlas gap"]  # unlinked (ADR 0022): no flow identity, no link target
    elif entry["type"] == "biosphere":
        out["flow"] = {
            "name": entry["name"],
            "uuid": entry.get("atlas flow uuid"),
            "compartment": [c for c in str(entry.get("categories") or "").split("::") if c],
            "database": entry.get("database"),
        }
        if entry.get("atlas biosphere3 uuid"):
            if entry.get("atlas flow list"):
                out["flow"]["list"] = entry["atlas flow list"]  # the library's own flow, where FEDEFL has none (ADR 0075)
            # ADR 0060: the open variant names the FEDEFL flow; the biosphere3 flow it stands for, and its units per unit
            out["flow"]["biosphere3"] = {"uuid": entry["atlas biosphere3 uuid"], **({"factor": entry["atlas biosphere3 factor"]} if entry.get("atlas biosphere3 factor") else {})}
        if entry.get("atlas split"):
            # ADR 0055: one of the flows an entry splits the exchange into, or a species counted as another
            out["flow"]["split"] = entry["atlas split"]
    elif entry.get("database") == db_name:
        out["atlas"] = {
            "code": entry.get("atlas code") or codes.get(_identity(entry)),
            "name": entry["name"],
            "reference_product": entry["reference product"],
            "location": entry["location"],
            **({"kind": entry["atlas link"]} if entry.get("atlas link") else {}),
            **({"check": entry["atlas check"]} if entry.get("atlas check") else {}),
            # ADR 0043: the exchange counts a component of this product; the amount is per kg of the product
            **({"content": entry["atlas content"]} if entry.get("atlas content") else {}),
        }
    else:
        out["link"] = {
            "database": entry.get("database"),
            "name": entry["name"],
            "reference_product": entry.get("reference product"),
            "location": entry.get("location"),
            "location_rule": entry.get("atlas location rule"),
        }
        if entry.get("atlas activity"):
            alternative = {"name": entry["atlas activity"], "reference product": entry["atlas reference product"], "location": entry["atlas location"], "unit": entry["unit"]}
            out["atlas_alternative"] = {
                "code": entry.get("atlas code") or codes.get(_identity(alternative)),
                "name": entry["atlas activity"],
                "reference_product": entry["atlas reference product"],
                "location": entry["atlas location"],
                **({"kind": entry["atlas link"]} if entry.get("atlas link") else {}),
                **({"check": entry["atlas check"]} if entry.get("atlas check") else {}),
            }
        if entry.get("atlas plant code"):
            # a market is the alternative; the plant behind it, for an input that pins the plant
            out["atlas_plant"] = {
                "code": entry["atlas plant code"],
                "name": entry.get("atlas plant activity"),
                "reference_product": entry.get("atlas plant reference product"),
                "location": entry.get("atlas plant location"),
                **({"check": entry["atlas plant check"]} if entry.get("atlas plant check") else {}),
            }
    return out


#: A market exchange's comment ends in ``(<status>: <source>)`` (build_lci.build_markets).
MARKET_NOTE = re.compile(r"^(?P<title>.*?) \((?P<status>cited|calculated|assumed|given): (?P<source>.*)\)$", re.S)


def _downloads(resources: list[dict], code: str, *, dataset_code: str | None = None, dataset_uuid: str | None = None, products: int = 1, model: str = "cutoff", default: bool = True, row: dict | None = None, variant: str | None = None) -> list[dict]:
    """The database files of the build that hold the activity, and how to find it in each: the
    workbook, the multifunctional JSON and the results table by code (the multifunctional file
    holds a dataset with several products under the dataset's code, unallocated), the openLCA
    JSON-LD package by process id (a dataset's unallocated multi-output process, with its
    allocation factors), the EcoSpold2 archive by its dataset file (ADR 0065; *row*: the activity's
    reference product and unit, *variant*: the build's). A file with this activity alone does not exist."""
    found = []
    for r in resources:
        path = r["path"]
        entry = {"path": path, "format": r.get("format") or _format(path, r.get("mediatype")), "mediatype": r.get("mediatype")}
        if r.get("format_version"):
            entry["format_version"] = r["format_version"]
        if path.endswith("-olca-jsonld.zip"):
            pid = _process_id(dataset_code, dataset_uuid, model, default) if dataset_code else _process_id(code, None, model, default)
            entry.update(select="process", value=pid, member=f"processes/{pid}.json")
            if dataset_code and products > 1:
                entry["note"] = "the dataset's unallocated multi-output process; this product's allocation factor is in it"
        elif path.endswith("-ecospold2.zip") and row is not None:
            member = dataset_member(variant or model, code, row["reference product"], row["unit"])
            entry.update(select="activity", value=member.split("/")[1].split("_")[0], member=member)
        elif path.endswith("-multifunctional.json"):
            single = not dataset_code or products == 1
            entry.update(select="code", value=code if single else dataset_code)
            if not single:
                entry["note"] = "the dataset unallocated, with all its products; this product is its desired_code"
        else:
            entry.update(select="code", value=code)
        found.append(entry)
    return found


def entries(
    activities: list,
    proxies: list,
    processes: list,
    products: Any,
    families: dict[str, dict],
    db_name: str,
    model: str,
    model_label: str,
    resources: list[dict],
    library: Path,
    version: str,
    site_location: str,
    markets: list | None = None,
    market_entries: list[dict] | None = None,
    default: bool = True,
    open_activities: list | None = None,
    variant: str | None = None,
) -> list[dict]:
    """The ``activities`` of ``datapackage.json``, sorted by code (see the module docstring).
    *markets* are the exported market activities, *market_entries* datapackage.json's
    ``markets`` (every market with its status, suppliers, facts and sources); *open_activities*
    the open background activities of the open variant (ADR 0052, kind ``open``, with their data
    quality)."""
    markets = list(markets or [])
    open_activities = list(open_activities or [])
    if variant is None:  # the EcoSpold2 identifiers' (ADR 0065); build_lci passes the one it writes the archive with
        variant = model + ("-open" if open_activities or db_name.endswith("-open") else "")
    codes = {_identity(a.exchanges[0]): a.row["code"] for a in [*activities, *proxies, *markets, *open_activities]}
    datasets = {(p.pid, d.data["id"]): (p, d) for p in processes for d in p.datasets}
    out: list[dict] = []
    gaps_of: dict[str, int] = {a.row["code"]: a.metadata.get("atlas gaps", 0) for a in activities}
    for activity in activities:
        meta, row = activity.metadata, activity.row
        process, dataset = datasets[(meta["atlas process"], meta["atlas dataset"])]
        by_key = {e["key"]: e for e in dataset.data["exchanges"]}
        stream_ids = _stream_ids(library, process.pid)
        dataset_products = sum(1 for e in dataset.data["exchanges"] if e["type"] == "product")
        doc = dataset.data
        product = products.chemicals.get(row.get("chemical") or "") or {}
        share = dataset.shares.get(row["key"])
        share = None if share is None else float(f"{share:.12g}")  # as build_lci._number writes the dataset's shares
        version_text = str(doc.get("version") or "0.1.0")
        authors = [a.get("name") for a in process.manifest.get("authors") or [] if isinstance(a, dict) and a.get("name")]
        out.append(
            {
                "code": row["code"],
                "kind": "dataset",
                "process": process.pid,
                "process_title": process.manifest.get("title", process.pid),
                "dataset": {"id": doc["id"], "path": dataset.path, "uuid": doc.get("uuid"), "version": version_text, "title": doc.get("title", "")},
                "activity_uuid": None,
                "name": row["name"],
                "reference_product": row["reference product"],
                "unit": row["unit"],
                "location": row["location"],
                "chemical": row.get("chemical"),
                "grade": row.get("grade"),
                "cas": product.get("cas"),
                "state": row.get("state") or None,
                "description": " ".join(str(doc.get("description") or "").split()),
                "header": {
                    "geography": {"location": row["location"], "dataset": doc.get("geography"), "background_site_default": site_location},
                    "time": doc.get("time") or ({"start": doc["year"]} if doc.get("year") else None),
                    "valid_until": doc.get("valid_until"),
                    "technology": doc.get("technology"),
                    "technology_level": doc.get("technology_level"),
                    "boundary": doc.get("boundary"),
                    "basis": doc.get("basis", "1 h of operation"),
                    "production_volume": doc.get("production_volume"),
                    "maturity": process.manifest.get("maturity"),
                    "classification": _classification(process, dataset, row, products, families),
                    "rights": doc.get("rights"),
                },
                "system_model": {"id": model, "label": model_label},
                "allocation": {
                    "method": dataset.allocation.get("method", "mass"),
                    "rule": dataset.rule,
                    "source": dataset.allocation_source,
                    "reason": dataset.reason,
                    "share": share,
                    "follows_hierarchy": dataset.finding is None,
                    "finding": dataset.finding,
                },
                "reference_exchange": {"key": row["key"], "amount": 1, "unit": row["unit"]},
                "exchanges": [_exchange(e, by_key.get(e.get("atlas key")), db_name, codes, stream_ids) for e in activity.exchanges[1:]],
                "closure": _closure(library, process, dataset),
                "superseded_by": row.get("superseded_by"),
                "citation": {
                    "text": f"{', '.join(authors) + ': ' if authors else ''}{row['reference product']}, from {process.manifest.get('title', process.pid)} (dataset {doc['id']} {version_text}), ChemE-as-Code Process Atlas LCI database {version}, activity {row['code']}. {database_citation(version)}",
                    "authors": authors,
                    "doi": None,
                },
                "downloads": _downloads(resources, row["code"], dataset_code=f"{process.pid}:{doc['id']}", dataset_uuid=doc.get("uuid"), products=dataset_products, model=model, default=default, row=row, variant=variant),
                "publication": "public" if is_public(process.manifest) else "preview",
                "preliminary": gaps_of[row["code"]] > 0,
                "gaps": gaps_of[row["code"]],
                # ADR 0039: exchanges linked to an estimate proxy; the chain is estimated, not modelled
                "estimated": meta.get("atlas estimates", 0) > 0,
                "estimates": meta.get("atlas estimates", 0),
            }
        )
    publication_of = {e["code"]: e["publication"] for e in out}
    for proxy in proxies:
        meta, row = proxy.metadata, proxy.row
        # an estimate proxy's library products (ADR 0039): public when each is, preliminary when one is
        providers = [e.get("atlas code") for e in proxy.exchanges[1:] if e.get("atlas code")]
        estimate = {"chemical": meta["atlas chemical"], "basis": meta["atlas basis"]} if meta.get("atlas estimate") else None
        if estimate is not None and row.get("allocation"):
            # ADR 0050: the route's co-products and the share of its inputs the proxy keeps
            estimate["allocation"] = row["allocation"]
        out.append(
            {
                "code": row["code"],
                "kind": "proxy",
                "process": None,
                "name": row["name"],
                "reference_product": row["reference product"],
                "unit": row["unit"],
                "location": row["location"],
                "description": proxy.comment.splitlines()[1] if len(proxy.comment.splitlines()) > 1 else "",
                "system_model": {"id": model, "label": model_label},
                "reference_exchange": {"key": None, "amount": 1, "unit": row["unit"]},
                "exchanges": [_exchange(e, {"title": e.get("atlas key", ""), "provenance": "assumed", "source": e.get("comment", "")}, db_name, codes) for e in proxy.exchanges[1:]],
                "closure": {"status": "not-assessed", "reason": f"{'an estimate' if estimate else 'a screening'} proxy of lci/mappings.yaml, not a dataset"},
                "estimate": estimate,
                "citation": {"text": f"{row['name']}, ChemE-as-Code Process Atlas LCI database {version}, activity {row['code']}. {database_citation(version)}", "authors": [], "doi": None},
                "downloads": _downloads(resources, row["code"], model=model, default=default, row=row, variant=variant),
                "publication": "preview" if any(publication_of.get(c) == "preview" for c in providers) else "public",
                "preliminary": any(gaps_of.get(c, 0) > 0 for c in providers),
                "gaps": 0,
                "estimated": estimate is not None,
            }
        )
    for activity in open_activities:
        row = activity.row
        out.append(
            {
                "code": row["code"],
                "kind": "open",
                "process": None,
                "name": row["name"],
                "reference_product": row["reference product"],
                "unit": row["unit"],
                "location": row["location"],
                "description": activity.comment.splitlines()[0],
                "system_model": {"id": model, "label": model_label},
                "reference_exchange": {"key": None, "amount": 1, "unit": row["unit"]},
                "exchanges": [_exchange(e, {"title": e.get("atlas key", ""), "provenance": "given", "source": e.get("comment", "")}, db_name, codes) for e in activity.exchanges[1:]],
                "closure": {"status": "not-assessed", "reason": f"an open background activity ({row['file']}), not a dataset"},
                "data_quality": row["data_quality"],
                "citation": {"text": f"{row['name']}, {row['location']}, ChemE-as-Code Process Atlas LCI database {version}, activity {row['code']}. {database_citation(version)}", "authors": [], "doi": None},
                "downloads": _downloads(resources, row["code"], model=model, default=default, row=row, variant=variant),
                "publication": "public",
                "preliminary": any(e.get("atlas gap") for e in activity.exchanges[1:]),
                "gaps": sum(1 for e in activity.exchanges[1:] if e.get("atlas gap")),
                "estimated": False,
            }
        )
    by_market = {m["code"]: m for m in market_entries or []}
    for market in markets:
        row = market.row
        info = by_market.get(row["code"], {})
        exchanges = []
        for e in market.exchanges[1:]:
            note = MARKET_NOTE.match(str(e.get("comment") or ""))
            title = note["title"] if note else e.get("atlas key", "")
            if str(e.get("atlas key", "")).startswith("supplier:"):
                title = f"Supplier {e['name']}, {title}"
            elif str(e.get("atlas key", "")).startswith("route:"):  # a route without an Atlas process (ADR 0047)
                title = f"Route {e['atlas key'][6:]} ({'gap' if e.get('atlas gap') else 'proxy'}), {title}"
            source = {"title": title, "provenance": note["status"] if note else "assumed", "source": note["source"] if note else e.get("comment", "")}
            exchanges.append(_exchange(e, source, db_name, codes))
        out.append(
            {
                "code": row["code"],
                "kind": "market",
                "process": None,
                "name": row["name"],
                "reference_product": row["reference product"],
                "unit": row["unit"],
                "location": row["location"],
                "chemical": row.get("chemical"),
                "grade": row.get("grade"),
                "cas": (products.chemicals.get(row.get("chemical") or "") or {}).get("cas"),
                "description": f"Market of {row['reference product']} in {row['location']} ({info.get('layer') or row.get('layer')}), {info.get('path', 'markets/')}.",
                "system_model": {"id": model, "label": model_label},
                "reference_exchange": {"key": None, "amount": 1, "unit": row["unit"]},
                "exchanges": exchanges,
                "market": {
                    k: info[k]
                    for k in ("layer", "technology", "region", "path", "gross", "suppliers", "facts", "not_exported", "consumption", "excluded", "status", "coverage")
                    if k in info
                },
                "closure": {"status": "not-assessed", "reason": "a market (markets/): its losses are stated as fractions, not balanced"},
                "citation": {"text": f"{row['name']}, {row['location']}, ChemE-as-Code Process Atlas LCI database {version}, activity {row['code']}. {database_citation(version)}", "authors": [], "doi": None},
                "downloads": _downloads(resources, row["code"], model=model, default=default, row=row, variant=variant),
                # set below: public when every supplier is
                "publication": None,
                # its own gaps are the routes without an Atlas process (ADR 0047)
                "preliminary": market.metadata.get("atlas gaps", 0) > 0 or any(gaps_of.get(s.get("code"), 0) > 0 for s in info.get("suppliers") or []),
                "gaps": market.metadata.get("atlas gaps", 0),
                "estimated": market.metadata.get("atlas estimates", 0) > 0,
                "estimates": market.metadata.get("atlas estimates", 0),
            }
        )
    # a market is public when every supplier is (a public build exports no other: build_markets)
    state = {e["code"]: e["publication"] for e in out}
    changed = True
    while changed:
        changed = False
        for entry in out:
            if entry["kind"] != "market" or entry["publication"] is not None:
                continue
            suppliers = [s["code"] for s in (entry["market"].get("suppliers") or [])]
            known = [state.get(c) for c in suppliers]
            if any(k == "preview" for k in known) or any(c not in state for c in suppliers):
                entry["publication"] = "preview"
            elif all(k == "public" for k in known):
                entry["publication"] = "public"
            else:
                continue
            state[entry["code"]] = entry["publication"]
            changed = True
    for entry in out:
        if entry["publication"] is None:  # a cycle of imports: not shown publicly
            entry["publication"] = "preview"
    used_by: dict[str, set[str]] = {}
    for entry in out:
        for exchange in entry["exchanges"]:
            # the plant behind a market (atlas_plant) is not linked by default: not a use
            for link in ("atlas", "atlas_alternative"):
                target = (exchange.get(link) or {}).get("code")
                if target:
                    used_by.setdefault(target, set()).add(entry["code"])
    for entry in out:
        entry["used_by"] = sorted(used_by.get(entry["code"], ()))
    return sorted(out, key=lambda e: e["code"])
