"""EcoSpold2 (ecoSpold02) export of the Atlas LCI build (ADR 0065, #1847).

``build_lci.py`` writes ``lci/<database>-ecospold2.zip`` in both variants from the same linked
activities as the workbook (``lci_results.network``): one ``.spold`` per exported activity
(allocated, single-output, per 1 unit of its reference product, cut-off), laid out as ecoinvent's
EcoSpold2 releases are, so that tools that read those read this:

- ``datasets/<activity id>_<product id>.spold``: the activity (name, geography, ISIC
  classification, time period, technology level and text, general comment with the licence and
  attribution), the reference product (output group 0, CPC where the registry has one, the annual
  production volume where the dataset states it), the technosphere inputs (input group 5) and the
  elementary exchanges (input or output group 4), each with its lognormal (``mu`` = ln of the amount,
  ``variance`` the basic uncertainty's (ln GSD)^2, ``varianceWithPedigreeUncertainty`` the total, the squared Brightway scale) and pedigree matrix;
- ``MasterData/``: the intermediate and elementary exchanges, units, geographies, compartments and
  activity names that the datasets use (``IntermediateExchanges.xml``, ``ElementaryExchanges.xml``,
  ``Units.xml``, ``Geographies.xml``, ``Compartments.xml``, ``ActivityNames.xml``); written here,
  holding only this database's entries;
- ``README.txt``: what the archive is, its licence (CC BY 4.0) and how to cite it.

Identifiers (uuid5 in the Atlas namespace, ``export_formats.atlas_uuid``; stable across versions):
an activity ``atlas_uuid("ecospold2", "activity", <variant>, <code>)`` (variant ``cutoff``,
``cutoff-open``, ``substitution``: the variants never overwrite each other in one tool); a product
(intermediate exchange) ``atlas_uuid("ecospold2", "intermediate exchange", <reference product>,
<unit>)``, shared by every activity that makes it, as ecoinvent shares a product between its
producers and markets; units, compartments and activity names likewise; a geography is the JSON-LD
package's location id (``atlas_uuid("location", <code>)``). An input another activity of the
database provides names that activity (``activityLinkId``) and its product: bw2io's
``SingleOutputEcospold2Importer`` links it, and the open variant links completely. In the default
variant a background input names its product by ecoinvent 3.11 cut-off's reference product (no
``activityLinkId``; the provider's name, product and location are in the exchange comment): map it
to your background, as with the JSON-LD package. **Elementary exchanges are biosphere3 flows in both
variants** (``elementaryExchangeId`` = the biosphere3 UUID, ecoinvent's elementary exchange id as
bw2io ships it): the open variant's FEDEFL flows go back through the crosswalk (ADR 0060: UUID,
name, compartment, unit, the amount times ``atlas biosphere3 factor``), as
``install(flows="biosphere3")`` does, so ecoinvent and SimaPro users' methods apply.

Left out of a dataset, and named in its general comment: a mapping gap (``atlas gap``, ADR 0022: no
flow identity to write) and a market's route without an Atlas process (ADR 0047), as the
installer leaves them out. Nothing of ecoinvent's (schema file, master data, identifiers other than
the biosphere3 flow UUIDs) is copied; the XML is written from the ecoSpold02 element names.

Deterministic: sorted entries, fixed dates (``FIXED_DATE``) and zip entry dates, so the same input
gives byte-identical output.
"""

from __future__ import annotations

import math
import xml.etree.ElementTree as ET
from typing import Any

import lci_flows
from export_formats import PEDIGREE_FACTORS, atlas_uuid
from lci_results import Node

ECOSPOLD2_FORMAT = "EcoSpold 2 (ecoSpold02)"
ECOSPOLD2_FORMAT_VERSION = "ecoSpold02 (EcoSpold 2.0 data format), single-output unit processes"
NS = "http://www.EcoInvent.org/EcoSpold02"
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"
#: the creation and edit stamp of every dataset: fixed, so the archive is reproducible (the build's
#: workbook uses the same date)
FIXED_DATE = "2000-01-01T00:00:00"
#: Brightway unit names -> the unit names of EcoSpold2 datasets (bw2io's normalize_units reads them back)
UNITS = {
    "kilogram": "kg",
    "kilowatt hour": "kWh",
    "megajoule": "MJ",
    "cubic meter": "m3",
    "square meter": "m2",
    "square meter-year": "m2*year",
    "meter": "m",
    "unit": "unit",
    "ton kilometer": "metric ton*km",
    "person kilometer": "person*km",
    "kilo Becquerel": "kBq",
    "normal cubic meter": "Nm3",
    "standard cubic meter": "Sm3",
}
#: ecoSpold02 technologyLevel: 0 undefined, 1 new, 2 modern, 3 current, 4 old, 5 outdated
TECHNOLOGY_LEVELS = {"new": 1, "modern": 2, "current": 3, "old": 4, "outdated": 5}
#: ecoSpold02 specialActivityType: 0 ordinary transforming activity, 1 market activity, 2 IO activity
ACTIVITY_TYPES = {"dataset": 0, "market": 1, "proxy": 0, "open": 0}
PEDIGREE = ("reliability", "completeness", "temporalCorrelation", "geographicalCorrelation", "furtherTechnologyCorrelation")
ORGANISATION = "ChemE-as-Code Process Atlas"
#: the time period of an activity whose chain states no year (ecoSpold02 requires one)
FALLBACK_YEAR = 2026
LICENCE = "CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)"


class EcoSpoldError(Exception):
    """An exchange the writer cannot express; the message says where and why."""


def activity_id(variant: str, code: str) -> str:
    return atlas_uuid("ecospold2", "activity", variant, code)


def product_id(reference_product: str, unit: str) -> str:
    return atlas_uuid("ecospold2", "intermediate exchange", reference_product, unit)


def dataset_member(variant: str, code: str, reference_product: str, unit: str) -> str:
    """The path of an activity's dataset inside the archive."""
    return f"datasets/{activity_id(variant, code)}_{product_id(reference_product, unit)}.spold"


def _unit(bw_unit: str, where: str) -> str:
    if bw_unit not in UNITS:
        raise EcoSpoldError(f"{where}: unit {bw_unit!r} has no EcoSpold2 unit name (export_ecospold2.UNITS)")
    return UNITS[bw_unit]


def _el(parent: ET.Element | None, tag: str, text: str | None = None, lang: bool = False, **attrs: Any) -> ET.Element:
    attributes = {k: str(v) for k, v in attrs.items() if v is not None}
    element = ET.Element(f"{{{NS}}}{tag}", attributes) if parent is None else ET.SubElement(parent, f"{{{NS}}}{tag}", attributes)
    if lang:
        element.set(XML_LANG, "en")
    if text is not None:
        element.text = text
    return element


def _texts(parent: ET.Element, tag: str, lines: list[str]) -> None:
    lines = [" ".join(str(line).split()) for line in lines if line and str(line).strip()]
    if not lines:
        return
    block = _el(parent, tag)
    for number, line in enumerate(lines):
        _el(block, "text", line, lang=True, index=number)


def _amount(value: float) -> str:
    text = repr(float(value))
    return "0" if text in ("0.0", "-0.0") else text.removesuffix(".0") if text.endswith(".0") else text


def _uncertainty(parent: ET.Element, entry: dict, amount: float, factor: float = 1.0) -> None:
    """The lognormal of a positive amount with the pedigree scores; nothing for a negative amount
    or an exchange without one. ecoSpold02's ``variance`` is the variance of the underlying normal,
    (ln GSD)^2: the *basic* uncertainty's only, and ``varianceWithPedigreeUncertainty`` the total
    (Brightway's scale is ln GSD, pedigree included). The basic part is the total less the pedigree
    scores' share, sum(ln U_i)^2 / 4 (the U_i are squared GSDs, ``PEDIGREE_FACTORS``). An exchange
    without pedigree scores has no split: the total in both, and no pedigree matrix."""
    if entry.get("uncertainty type") != 2 or amount <= 0 or entry.get("scale") in (None, ""):
        return
    total = float(entry["scale"]) ** 2
    variance, scores = total, []
    if entry.get("atlas pedigree"):
        scores = [s.strip() for s in str(entry["atlas pedigree"]).split(",")]
        if len(scores) == 5 and all(s in "12345" and s for s in scores):
            share = sum(math.log(factors[int(score) - 1]) ** 2 for (_, factors), score in zip(PEDIGREE_FACTORS, scores, strict=True)) / 4
            variance = max(total - share, 0.0)
        else:
            scores = []
    block = _el(parent, "uncertainty")
    _el(block, "lognormal", meanValue=_amount(amount), mu=_amount(math.log(amount)), variance=_amount(variance), varianceWithPedigreeUncertainty=_amount(total))
    if scores:
        _el(block, "pedigreeMatrix", **dict(zip(PEDIGREE, scores, strict=True)))
        _el(block, "comment", "Lognormal from the Atlas build: variance = (ln GSD)^2 of the basic uncertainty, varianceWithPedigreeUncertainty = (ln GSD)^2 with the pedigree scores of the matrix (Brightway's scale squared).", lang=True)
    else:
        _el(block, "comment", "Lognormal from the Atlas build: variance = varianceWithPedigreeUncertainty = (ln GSD)^2 (Brightway's scale squared); the build keeps no split of the basic and the pedigree part for this exchange.", lang=True)


class _Master:
    """The MasterData entries the datasets use."""

    def __init__(self) -> None:
        self.units: dict[str, str] = {}
        self.products: dict[str, dict] = {}
        self.flows: dict[str, dict] = {}
        self.geographies: dict[str, str] = {}
        self.compartments: dict[tuple[str, str], str] = {}
        self.names: dict[str, str] = {}

    def unit(self, name: str) -> str:
        return self.units.setdefault(name, atlas_uuid("ecospold2", "unit", name))

    def compartment(self, categories: list[str]) -> tuple[str, str, str]:
        top = categories[0] if categories else "unspecified"
        sub = "::".join(categories[1:]) or "unspecified"
        cid = self.compartments.setdefault((top, sub), atlas_uuid("ecospold2", "compartment", top, sub))
        return cid, top, sub


def _comment_lines(node: Node, fact: dict, citation: str, version: str, extra: list[str]) -> list[str]:
    activity = node.activity
    lines = [line for line in str(activity.comment or "").splitlines() if line.strip()]
    lines.append(f"Atlas activity code: {activity.row['code']} (ChemE-as-Code Process Atlas LCI database {version}).")
    if fact.get("status"):
        lines.append(f"Data quality: {fact['status']}" + (f"; reference year {fact['year']}" if fact.get("year") else "") + ".")
    if fact.get("sources"):
        lines.append(f"Main sources: {fact['sources']}.")
    lines.extend(extra)
    lines.append(f"Licence: {LICENCE}. Attribution: {citation}")
    return lines


def _exchange_comment(entry: dict, note: str = "") -> str:
    parts = [f"Atlas key {entry['atlas key']}." if entry.get("atlas key") else ""]
    if entry.get("comment"):
        parts.append(f"{' '.join(str(entry['comment']).split())}.")
    if entry.get("atlas carrier"):
        parts.append(f"Carrier: {entry['atlas carrier']}.")
    if entry.get("atlas estimate"):
        parts.append(f"{entry['atlas estimate']}.")
    if entry.get("atlas check"):
        parts.append(f"Link: {entry['atlas check']}.")
    if note:
        parts.append(note)
    return " ".join(p for p in parts if p)


def _dataset(node: Node, nodes: dict[str, Node], fact: dict, variant: str, open_flows: bool, crosswalk: dict, master: _Master, citation: str, version: str) -> tuple[str, bytes]:
    activity = node.activity
    row, code = activity.row, activity.row["code"]
    where = f"ecospold2 {code}"
    aid = activity_id(variant, code)
    pid = product_id(row["reference product"], row["unit"])
    root = _el(None, "ecoSpold")
    stem = _el(root, "activityDataset")
    description = _el(stem, "activityDescription")
    kind = fact.get("kind") or "dataset"
    special = 2 if fact.get("io") else ACTIVITY_TYPES.get(kind, 0)
    name_id = master.names.setdefault(row["name"], atlas_uuid("ecospold2", "activity name", row["name"]))
    act = _el(description, "activity", id=aid, activityNameId=name_id, inheritanceDepth=0, type=1, specialActivityType=special)
    _el(act, "activityName", row["name"], lang=True)
    if fact.get("boundary"):
        _el(act, "includedActivitiesStart", f"From the inputs at the plant's battery limit ({fact['boundary']}).", lang=True)
        _el(act, "includedActivitiesEnd", "The reference product at the plant gate.", lang=True)
    left_out = [
        f"{'Mapping gap' if k == 'gap' else 'Market route without an Atlas process'} left out of this dataset (UNLINKED, {'ADR 0022' if k == 'gap' else 'ADR 0047'}): "
        f"{e.get('atlas key')} {e.get('name')}, {_amount(e['amount'])} {e.get('unit')}; {e.get('atlas gap')}"
        for k, e in node.unlinked
    ]
    _texts(act, "generalComment", _comment_lines(node, fact, citation, version, left_out))
    for tag in ("ChemE-as-Code Atlas", "CC-BY-4.0", *(["open background variant"] if open_flows else [])):
        _el(act, "tag", tag)
    for isic in fact.get("isic") or []:
        block = _el(description, "classification", classificationId=atlas_uuid("ecospold2", "classification", "ISIC rev.4", isic))
        _el(block, "classificationSystem", "ISIC rev.4", lang=True)
        _el(block, "classificationValue", isic, lang=True)
    location = row["location"]
    master.geographies[location] = atlas_uuid("location", location)
    geography = _el(description, "geography", geographyId=master.geographies[location])
    _el(geography, "shortname", location, lang=True)
    _texts(geography, "comment", [fact.get("geography") or ""])
    technology = _el(description, "technology", technologyLevel=TECHNOLOGY_LEVELS.get(str(fact.get("technology_level") or "").lower(), 0))
    _texts(technology, "comment", [fact.get("technology") or ""])
    period = fact.get("period")
    if period:
        start, end = int(period[0]), int(period[1] or period[0])
        time = _el(description, "timePeriod", startDate=f"{start}-01-01", endDate=f"{end}-12-31", isDataValidForEntirePeriod="true")
        if fact.get("period_from"):
            _texts(time, "comment", [f"No reference year of its own: the latest of the activities it links ({fact['period_from']})."])
    else:  # nothing in its chain states a year: the period is required, so it is the build's, said so
        time = _el(description, "timePeriod", startDate=f"{FALLBACK_YEAR}-01-01", endDate=f"{FALLBACK_YEAR}-12-31", isDataValidForEntirePeriod="false")
        _texts(time, "comment", [f"No reference year is stated for this activity or its inputs: {FALLBACK_YEAR}, the year of the Atlas's first release, stands in because the format requires a period; it is not a period of data."])
    scenario = _el(description, "macroEconomicScenario", macroEconomicScenarioId=atlas_uuid("ecospold2", "macro-economic scenario", "Business-as-Usual"))
    _el(scenario, "name", "Business-as-Usual", lang=True)

    flow_data = _el(stem, "flowData")
    unit = _unit(row["unit"], where)
    product = master.products.setdefault(pid, {"name": row["reference product"], "unit": unit, "cpc": [], "info": []})
    product["cpc"] = sorted({*product["cpc"], *(fact.get("cpc") or [])})  # whichever dataset states one, in any visiting order
    master.products[pid]["info"].append(code)
    volume = fact.get("volume")
    reference = _el(
        flow_data, "intermediateExchange", id=atlas_uuid("ecospold2", "exchange", variant, code, "0"), unitId=master.unit(unit), amount="1",
        intermediateExchangeId=pid, productionVolumeAmount=_amount(volume["amount"]) if volume and str(volume.get("unit", "")).strip() == f"{unit}/a" else None,
    )
    _el(reference, "name", row["reference product"], lang=True)
    _el(reference, "unitName", unit, lang=True)
    if volume:
        _el(reference, "comment", f"Annual production volume: {volume['amount']:g} {volume.get('unit', '')} ({volume.get('source', 'the dataset')}).", lang=True)
    for cpc in fact.get("cpc") or []:
        block = _el(reference, "classification", classificationId=atlas_uuid("ecospold2", "classification", "CPC", cpc))
        _el(block, "classificationSystem", "CPC", lang=True)
        _el(block, "classificationValue", cpc, lang=True)
    _el(reference, "outputGroup", "0")

    biosphere3 = crosswalk.get("flows") or {}
    for number, (entry, (kind_of, target)) in enumerate(zip(activity.exchanges[1:], node.links, strict=True), start=1):
        if kind_of in ("gap", "route"):
            continue
        eid = atlas_uuid("ecospold2", "exchange", variant, code, str(number))
        amount = float(entry["amount"])
        if kind_of == "flow":
            if open_flows:
                uuid = str(entry.get("atlas biosphere3 uuid") or "")
                cross = biosphere3.get(uuid)
                if cross is None:
                    raise EcoSpoldError(f"{where}: {entry.get('name')} has no biosphere3 flow in the crosswalk (ADR 0060)")
                factor = float(entry.get("atlas biosphere3 factor") or 1.0)
                name, categories, bw_unit, amount = cross["biosphere3"]["name"], list(cross["biosphere3"]["categories"]), cross["biosphere3"]["unit"], amount * factor
                note = f"{'Library flow (' + str(entry['atlas flow list']) + ', not FEDEFL, ADR 0075)' if entry.get('atlas flow list') else 'FEDEFL flow'} {entry.get('atlas flow uuid')} in the open variant (ADR 0060), back to its biosphere3 flow" + (f" (x {factor:g})" if factor != 1.0 else "") + "."
            else:
                name, categories, bw_unit, note = entry["name"], [c for c in str(entry.get("categories") or "").split("::") if c], entry["unit"], ""
                uuid = target or (lci_flows.entry_of(entry, crosswalk)[0] if crosswalk.get("_by_name") else None) or ""
                if not uuid:  # as the JSON-LD package: an Atlas identifier, said so
                    uuid = atlas_uuid("flow", "elementary", name, "::".join(categories), bw_unit)
                    note = "Atlas identifier (uuid5), NOT a biosphere3 UUID: map this flow by name and compartment."
            flow_unit = _unit(bw_unit, where)
            cid, top, sub = master.compartment(categories)
            master.flows.setdefault(uuid, {"name": name, "unit": flow_unit, "compartment": (cid, top, sub)})
            exchange = _el(flow_data, "elementaryExchange", id=eid, unitId=master.unit(flow_unit), amount=_amount(amount), elementaryExchangeId=uuid)
            _el(exchange, "name", name, lang=True)
            _el(exchange, "unitName", flow_unit, lang=True)
            _el(exchange, "comment", _exchange_comment(entry, note), lang=True)
            _uncertainty(exchange, entry, amount)
            compartment = _el(exchange, "compartment", subcompartmentId=cid)
            _el(compartment, "compartment", top, lang=True)
            _el(compartment, "subcompartment", sub, lang=True)
            resource = top.startswith("natural resource") or top == "resource"
            _el(exchange, "inputGroup" if resource else "outputGroup", "4")
            continue
        if kind_of == "activity":
            provider = nodes[target].activity.row
            link_product, link_unit = provider["reference product"], provider["unit"]
            link_id, note = activity_id(variant, target), f"Provider: Atlas activity {target}."
            if entry.get("atlas activity") and entry.get("database") != node.activity.exchanges[0].get("database"):
                note += f" Background alternative by name: {entry['name']} | {entry['reference product']} | {entry.get('location') or ''}."
        else:  # a background input by name (default variant)
            link_product, link_unit, link_id = entry["reference product"], entry["unit"], None
            site = " (the plant site: replace it with yours)" if entry.get("atlas location rule") == "site" else ""
            note = f"Provider by name (ecoinvent 3.11 cut-off naming, map it to your background): {entry['name']} | {entry['reference product']} | {entry.get('location') or ''}{site}."
        flow_unit = _unit(entry["unit"], where)
        if flow_unit != _unit(link_unit, where):
            raise EcoSpoldError(f"{where}: {entry.get('atlas key')} in {entry['unit']}, its provider's product in {link_unit}")
        link_pid = product_id(link_product, link_unit)
        master.products.setdefault(link_pid, {"name": link_product, "unit": flow_unit, "cpc": [], "info": []})
        if link_id is None:
            master.products[link_pid]["background"] = True
        exchange = _el(flow_data, "intermediateExchange", id=eid, unitId=master.unit(flow_unit), amount=_amount(amount), intermediateExchangeId=link_pid, activityLinkId=link_id)
        _el(exchange, "name", link_product, lang=True)
        _el(exchange, "unitName", flow_unit, lang=True)
        _el(exchange, "comment", _exchange_comment(entry, note), lang=True)
        _uncertainty(exchange, entry, amount)
        _el(exchange, "inputGroup", "5")

    validation = _el(stem, "modellingAndValidation")
    representativeness = _el(validation, "representativeness", systemModelId=atlas_uuid("ecospold2", "system model", variant))
    _el(representativeness, "systemModelName", "Atlas attributional cut-off (docs/system-model.md)" if variant.startswith("cutoff") else "Atlas attributional, substitution variant (docs/system-model.md)", lang=True)
    _el(representativeness, "samplingProcedure", f"{fact.get('status') or 'Atlas activity'}. Sources: {fact.get('sources') or 'see the general comment'}.", lang=True)
    admin = _el(stem, "administrativeInformation")
    person = atlas_uuid("ecospold2", "person", ORGANISATION)
    _el(admin, "dataEntryBy", personId=person, isActiveAuthor="false", personName=ORGANISATION)
    _el(admin, "dataGeneratorAndPublication", personId=person, personName=ORGANISATION, dataPublishedIn="0", isCopyrightProtected="true", accessRestrictedTo="0")
    major, minor, revision = (list(map(int, [p if p.isdigit() else "0" for p in str(version).split(".")[:3]])) + [0, 0, 0])[:3]
    _el(admin, "fileAttributes", majorRelease=major, minorRelease=minor, majorRevision=revision, minorRevision=0, defaultLanguage="en",
        creationTimestamp=FIXED_DATE, lastEditTimestamp=FIXED_DATE, internalSchemaVersion="2.0", fileGenerator="ChemE-as-Code Process Atlas build_lci.py", fileTimestamp=FIXED_DATE)
    return dataset_member(variant, code, row["reference product"], row["unit"]), _xml(root)


def _xml(root: ET.Element) -> bytes:
    ET.register_namespace("", NS)
    ET.indent(root, space="  ")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True) + b"\n"


def _master_files(master: _Master) -> dict[str, bytes]:
    files = {}
    units = _el(None, "validUnits")
    for name, uid in sorted(master.units.items()):
        unit = _el(units, "unit", id=uid)
        _el(unit, "name", name, lang=True)
    files["MasterData/Units.xml"] = _xml(units)
    products = _el(None, "validIntermediateExchanges")
    for pid, item in sorted(master.products.items(), key=lambda kv: (kv[1]["name"], kv[0])):
        product = _el(products, "intermediateExchange", id=pid, unitId=master.unit(item["unit"]))
        _el(product, "name", item["name"], lang=True)
        _el(product, "unitName", item["unit"], lang=True)
        for cpc in item["cpc"]:
            block = _el(product, "classification", classificationId=atlas_uuid("ecospold2", "classification", "CPC", cpc))
            _el(block, "classificationSystem", "CPC", lang=True)
            _el(block, "classificationValue", cpc, lang=True)
        if item["info"]:
            info = f"ChemE-as-Code Atlas product, made by {', '.join(sorted(item['info']))}."
        else:
            info = "Background product named as in ecoinvent 3.11 cut-off (unchecked against a licensed copy); an Atlas identifier: map it to your background's product."
        _texts(product, "productInformation", [info])
    files["MasterData/IntermediateExchanges.xml"] = _xml(products)
    flows = _el(None, "validElementaryExchanges")
    for uuid, item in sorted(master.flows.items(), key=lambda kv: (kv[1]["name"], kv[0])):
        flow = _el(flows, "elementaryExchange", id=uuid, unitId=master.unit(item["unit"]))
        _el(flow, "name", item["name"], lang=True)
        _el(flow, "unitName", item["unit"], lang=True)
        cid, top, sub = item["compartment"]
        compartment = _el(flow, "compartment", subcompartmentId=cid)
        _el(compartment, "compartment", top, lang=True)
        _el(compartment, "subcompartment", sub, lang=True)
    files["MasterData/ElementaryExchanges.xml"] = _xml(flows)
    compartments = _el(None, "validCompartments")
    for top in sorted({t for t, _ in master.compartments}):
        compartment = _el(compartments, "compartment", id=atlas_uuid("ecospold2", "compartment", top))
        _el(compartment, "name", top, lang=True)
        for (t, sub), cid in sorted(master.compartments.items()):
            if t == top:
                item = _el(compartment, "subcompartment", id=cid)
                _el(item, "name", sub, lang=True)
    files["MasterData/Compartments.xml"] = _xml(compartments)
    geographies = _el(None, "validGeographies")
    for short, gid in sorted(master.geographies.items()):
        geography = _el(geographies, "geography", id=gid)
        _el(geography, "name", short, lang=True)
        _el(geography, "shortname", short, lang=True)
    files["MasterData/Geographies.xml"] = _xml(geographies)
    names = _el(None, "validActivityNames")
    for name, nid in sorted(master.names.items()):
        item = _el(names, "activityName", id=nid)
        _el(item, "name", name, lang=True)
    files["MasterData/ActivityNames.xml"] = _xml(names)
    return files


def _periods(nodes: dict[str, Node], facts: dict[str, dict]) -> dict[str, dict]:
    """A market or proxy states no year of its own: its period is the latest of the activities it
    links (its suppliers, its inputs), through the chain."""
    found = {code: dict(fact) for code, fact in facts.items()}
    for _ in range(len(nodes)):
        changed = False
        for code, node in nodes.items():
            fact = found.setdefault(code, {})
            if fact.get("period") and not fact.get("period_from"):
                continue
            years = [(found.get(t) or {}).get("period") for t in node.inputs]
            years = [y for y in years if y]
            if years:
                latest = max(years, key=lambda y: (int(y[1] or y[0]), int(y[0])))
                if fact.get("period") != latest:
                    fact["period"], fact["period_from"] = latest, "suppliers and inputs"
                    changed = True
        if not changed:
            break
    return found


def build_ecospold2(nodes: dict[str, Node], facts: dict[str, dict], db_name: str, version: str, variant: str, open_flows: bool, crosswalk: dict, citation: str, readme: list[str]) -> dict[str, bytes]:
    """The archive as {path: bytes}: a dataset per activity of *nodes* (``lci_results.network``),
    the MasterData they use and a README."""
    master = _Master()
    facts = _periods(nodes, facts)
    files: dict[str, bytes] = {}
    for code, node in sorted(nodes.items()):
        path, data = _dataset(node, nodes, facts.get(code, {}), variant, open_flows, crosswalk, master, citation, version)
        if path in files:
            raise EcoSpoldError(f"ecospold2 {code}: {path} twice")
        files[path] = data
    files.update(_master_files(master))
    files["README.txt"] = ("\n".join([
        f"{db_name}: the ChemE-as-Code Process Atlas LCI database in EcoSpold 2 (ecoSpold02) format.",
        "",
        f"datasets/: {len(nodes)} single-output unit processes (allocated, attributional cut-off), one file per activity, named <activity id>_<product id>.spold.",
        "MasterData/: the products (intermediate exchanges), elementary exchanges (biosphere3 UUIDs), units, geographies, compartments and activity names they use.",
        *readme,
        "",
        f"Licence: {LICENCE}. Attribution: {citation}",
        "Documentation: https://github.com/ChemE-as-Code/process-library (docs/using-the-lci-database.md, lci/README.md).",
        "",
    ])).encode("utf-8")
    return files
