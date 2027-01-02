"""Flows of the impact categories beyond climate change of the open background activities (#1813, #1818, ADR 0052).

Every activity of ``lci/open/*.yaml`` states these categories:

- **energy resources**: the fuel or renewable energy where it enters the open background (fuel supply,
  electricity, transport whose fuel is no input), net calorific value;
- **water**: withdrawal (a resource flow) and consumption (evaporation, water to air) of electricity
  generation, and the withdrawal of the water-supply activities;
- **particulate matter and its precursors** (SO2, NOx, NH3): combustion, and mining, coke, glass and
  steel processes the EMEP/EEA guidebook has a factor for;
- **acidification** (SO2, NOx, NH3) and **photochemical ozone formation** (NOx, NMVOC, CO, methane): the same
  combustion and process factor sets;
- **freshwater eutrophication** (phosphorus to water) and **marine eutrophication** (nitrogen to water), each by itself:
  field losses of the crops;
- **mineral resources**: the metal or mineral in the product of a mine, or in a primary metal;
- **human toxicity** and **freshwater ecotoxicity**: trace emissions to air, inventory only (#1817);
- **ozone depletion** and **ionising radiation**: not modelled, and said so.

The factors and the rules per activity are ``lci/open/sources/category-factors.yaml``. An activity carries
only its own direct flows; what its inputs carry comes through the links (no double counting). Its
``data_quality.notes`` end with one statement that says, per category, ``carried here``, ``through the
inputs`` or ``not modelled``: nothing is left out silently.

The generators (``open_electricity.py`` and the others) call :func:`apply` on the activities they write.
The hand-written files are edited in place, with their comments: the added list items stand between the
marker comments below and the statement has a fixed beginning and end, so a second run replaces the first.

    python3 scripts/open_categories.py --library .            # write the hand-written files
    python3 scripts/open_categories.py --library . --check    # fail when one is stale
"""

from __future__ import annotations

import argparse
import re
import sys
import textwrap
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path

import yaml

FACTORS = Path("lci/open/sources/category-factors.yaml")
OPEN = Path("lci/open")
BEGIN, END = "# >>> scripts/open_categories.py", "# <<< scripts/open_categories.py"
STATEMENT, LAST = "Impact categories beyond climate change.", "(rules in lci/open/sources/category-factors.yaml)."
#: how the source of a mineral resource row begins
MINERAL = "Extraction: "
CARRIED, INPUTS, NOT = "carried here", "through the inputs", "not modelled"
CATEGORIES = (
    "Energy resources", "Water", "Particulate matter and precursors", "Acidification", "Photochemical ozone formation",
    "Freshwater eutrophication", "Marine eutrophication", "Mineral resources", "Ozone depletion", "Ionising radiation",
    "Human toxicity", "Freshwater ecotoxicity",
)
#: the flows that make an activity carry a category of #1818, by biosphere3 name, and how the statement names them
ACIDIFYING = {"Sulfur dioxide": "SO2", "Nitrogen oxides": "NOx", "Ammonia": "NH3"}
OZONE_FORMING = {
    "Nitrogen oxides": "NOx", "NMVOC, non-methane volatile organic compounds": "NMVOC", "Carbon monoxide, fossil": "CO",
    "Carbon monoxide, non-fossil": "CO", "Methane, fossil": "methane", "Methane, non-fossil": "methane",
}
#: the nutrient that limits growth decides the category: phosphorus in fresh water, nitrogen in the sea
FRESHWATER = {"Phosphate": "phosphate run off"}
MARINE = {"Nitrate": "nitrate leached"}
#: what the water factors of category-factors.yaml are (scripts/open_cooling_water.py)
WATER_BASIS = "US EIA 2024, medians of plants with cooling towers, gal per MWh withdrawn/consumed, tower cooling ASSUMED"
TRACE = ("hg", "cd", "pb", "ars", "cr", "ni", "bap", "teq")
POLLUTANTS = ("pm25", "pm10", "tsp", "so2", "nox", "nh3", "co", "co-bio", "nmvoc")


def sig(value: float, digits: int = 6) -> float:
    return float(f"{value:.{digits}g}")


def load_factors(library: Path) -> dict:
    return yaml.safe_load((library / FACTORS).read_text(encoding="utf-8"))


@dataclass
class Plan:
    """What the categories add to one activity."""

    resources: list[dict] = field(default_factory=list)
    emissions: list[dict] = field(default_factory=list)
    has_traces: bool = False
    refs: list[str] = field(default_factory=list)
    status: dict[str, str] = field(default_factory=dict)

    def add(self, factors: dict, kind: str, flow: str, amount: float, source: str, *refs: str) -> None:
        if amount <= 0:
            return
        self.has_traces |= flow in TRACE
        spec = factors["flows"][flow]
        item = {"flow": {k: spec[k] for k in ("uuid", "name", "categories", "unit")}, "amount": sig(amount), "source": source}
        item["flow"]["categories"] = list(spec["categories"])
        getattr(self, kind).append(item)
        self.refs += [r for r in refs if r not in self.refs]


def energy(plan: Plan, factors: dict, flow: str, mj: float, basis: str, *refs: str) -> None:
    """*mj* of a carrier as its resource flow, in the flow's own unit."""
    spec = factors["flows"][flow]
    per = "" if spec["mj"] == 1 else f" / {spec['mj']:g} MJ per {spec['unit']} ({spec['source']})"
    plan.add(factors, "resources", flow, mj / spec["mj"], f"Energy: {mj:.6g} MJ net{per}. {basis}", *([spec["ref"]] if spec.get("ref") else []), *refs)


def size_classes(g: dict[str, float]) -> dict[str, float]:
    """The exclusive size classes (ADR 0055) and the gases, from cumulative TSP and PM10."""
    out = {k: v for k, v in g.items() if k not in ("tsp", "pm10", "pm25")}
    if "pm25" in g:
        out |= {"pm25": g["pm25"], "pm10": g["pm10"] - g["pm25"], "tsp": g["tsp"] - g["pm10"]}
    return out


def particulates(plan: Plan, factors: dict, terms: list[tuple[str, float]], basis: str) -> None:
    """The emissions of one or more (set, amount of GJ or kg): one item per pollutant."""
    total: dict[str, float] = {}
    for name, amount in terms:
        for pollutant, grams in size_classes(factors["sets"][name]["g"]).items():
            total[pollutant] = total.get(pollutant, 0.0) + grams * amount / 1000.0
    refs = [factors["sets"][name]["ref"] for name, _ in terms]
    for pollutant in POLLUTANTS:
        plan.add(factors, "emissions", pollutant, sig(total.get(pollutant, 0.0), 9), basis, *refs)
    traces(plan, factors, terms, basis)


def traces(plan: Plan, factors: dict, terms: list[tuple[str, float]], basis: str) -> None:
    """Combine the contributions of fuels in a mix before rounding to kg."""
    total: dict[str, float] = {}
    refs = []
    for name, amount in terms:
        key = factors["trace_proxy"].get(name, name)
        if key != name:
            basis += f" ASSUMED trace proxy {key} (EMEP/EEA 2023, 1.A.1.a)."
            refs.append("emep-1a1")
        for flow, mg in factors["trace_mg"].get(key, {}).items():
            total[flow] = total.get(flow, 0.0) + mg * amount
    for flow, mg in total.items():
        plan.add(factors, "emissions", flow, mg * 1e-6, basis, *refs)


def set_text(factors: dict, name: str, amount: float, of: str) -> str:
    spec = factors["sets"][name]
    unit = {"GJ": "GJ of fuel", "kg": "kg of fuel", "product": "kg"}[spec["per"]]
    return f"{spec['text']}; {amount:.5g} {unit} ({of})"


def further(plan: Plan, emissions: list[dict], inputs: list[dict], unknown: str) -> None:
    """The status of the categories of #1818, from the flows the activity ends up with (its own *emissions*
    and the plan's)."""
    names = {e["flow"]["name"] for e in [*emissions, *plan.emissions]}
    rest = "; the rest through the inputs" if inputs else ""

    def state(category: str, flows: dict[str, str], own: str) -> None:
        found = list(dict.fromkeys(says for name, says in flows.items() if name in names))
        if found:
            plan.status[category] = f"{CARRIED}, {' and '.join([', '.join(found[:-1]), found[-1]] if found[1:] else found)}{rest}"
        else:
            plan.status[category] = f"{INPUTS} only, as far as each carries it; {own} not modelled" if inputs else f"{NOT}, {unknown}"

    state("Acidification", ACIDIFYING, "own acid gases")
    state("Photochemical ozone formation", OZONE_FORMING, "own NMVOC, CO and NOx")
    state("Freshwater eutrophication", FRESHWATER, "own phosphorus to water")
    state("Marine eutrophication", MARINE, "own nitrogen to water")
    minerals = [r["flow"]["name"].lower() for r in plan.resources if r["flow"]["categories"] == ["natural resource", "in ground"] and r["source"].startswith(MINERAL)]
    if minerals:
        plan.status["Mineral resources"] = f"{CARRIED}, {' and '.join(minerals)} taken from the ground, losses counted only where the row says so{rest}"
    else:
        plan.status["Mineral resources"] = f"{INPUTS} only, as far as each carries it; any ore or rock taken here not modelled" if inputs else f"{NOT}, {unknown}"
    for category in ("Human toxicity", "Freshwater ecotoxicity"):
        if plan.has_traces:
            plan.status[category] = f"{CARRIED}, coarse air inventory (ASSUMED 0.1 to 10 times estimate){rest}"
        else:
            plan.status[category] = f"{INPUTS} only where available" if inputs else f"{NOT}, no trace factor applied"
    plan.status["Ozone depletion"] = f"{NOT}, no loss of an ozone-depleting substance is counted in the open activities"
    plan.status["Ionising radiation"] = f"{NOT}, the open flow list of the library holds no radionuclide"


def missing_water(rules: dict, technologies: Iterable[str]) -> str:
    """The uses of water of a mix that count as zero for want of a source, for the statement of the category."""
    names = [rules[tid]["water_missing"] for tid in technologies if "water_missing" in rules[tid]]
    return f"; water of {' and '.join(names)} not modelled" if names else ""


def electricity_plan(factors: dict, technologies: dict, shares: dict[str, float], gross: float = 1.0, emissions: list[dict] | None = None) -> Plan:
    """Per kWh delivered of a generation mix: *shares* by technology of electricity-factors.yaml and
    *gross* = 1 / (1 - loss), the kWh generated per kWh delivered; *emissions*, the activity's own."""
    plan, rules = Plan(), factors["technologies"]
    found = {tid: share for tid, share in shares.items() if share > 0}
    where = "" if len(found) == 1 and gross == 1.0 else f", times the share and 1 / (1 - loss) {gross:.4f}"
    withdrawn = evaporated = 0.0
    burnt: list[tuple[str, float]] = []
    for tid, share in found.items():
        rule = rules[tid]
        efficiency = rule.get("efficiency") or technologies[tid]["efficiency"]["value"]
        text = rule.get("efficiency_text") or ("the electricity itself" if efficiency == 1 else f"efficiency {efficiency:g} of electricity-factors.yaml")
        fuel = 3.6 / efficiency
        energy(plan, factors, rule["resource"], fuel * share * gross, f"{tid} {share:.4f} of the generation, 3.6 MJ / {efficiency:g} ({text}){where}.", *([rule["ref"]] if rule.get("ref") else ["own"]))
        withdrawn += share * gross * rule["water"][0]
        evaporated += share * gross * rule["water"][1]
        if "set" in rule:
            burnt.append((rule["set"], fuel / 1000.0 * share * gross))
    gal = factors["water_m3_per_kwh_of_gal_per_mwh"]
    basis = "; ".join(f"{tid} {rules[tid]['water'][0]:g}/{rules[tid]['water'][1]:g}" for tid in found if rules[tid]["water"][0] > 0)
    basis = f"{WATER_BASIS}: {basis}{where}"
    water_refs = ["eia-water", *(rules[tid]["water_ref"] for tid in found if "water_ref" in rules[tid])]
    missing = missing_water(rules, found)
    plan.add(factors, "resources", "water-cooling", withdrawn * gal, f"Water withdrawal. {basis}.", *water_refs)
    plan.add(factors, "emissions", "water-to-air", evaporated * gal, f"Water consumption (evaporation). {basis}.", *water_refs)
    plan.add(factors, "emissions", "water-to-river", sig((withdrawn - evaporated) * gal, 9), f"Water returned, withdrawal less consumption. {basis}.", *water_refs)
    if burnt:
        alone = len(burnt) == 1
        texts = "; ".join(f"{factors['sets'][name]['text']}, {gj:.5g} GJ" if alone else f"{name} {gj:.5g} GJ" for name, gj in burnt)
        if not alone:
            texts = f"EMEP/EEA 2023, 1.A.1.a Tier 1 (sets of category-factors.yaml), {texts}"
        particulates(plan, factors, burnt, f"Combustion at the plant: {texts}{where}.")
    plan.status = {
        "Energy resources": f"{CARRIED}, the energy generated from; that of building plants and supplying fuel not modelled",
        "Water": (f"{CARRIED}, plant operation with tower cooling (ASSUMED){missing}" if withdrawn > 0 else f"{NOT}, {rules[next(iter(found))]['water_text']}")
        + ("; reservoir evaporation not modelled" if "hydro" in found and len(found) > 1 else ""),
        "Particulate matter and precursors": (f"{CARRIED}, combustion at the plant" + ("" if len(burnt) == len(found) else ", none for the other technologies") + "; fuel supply and construction not modelled")
        if burnt else f"{NOT}, no combustion at the plant; construction and fuel supply left out",
    }
    further(plan, emissions or [], [], "no such flow at the plant; construction and fuel supply left out")
    return plan


def plan_for(act: dict, factors: dict, extra: Plan | None = None, diesel: str | None = None) -> Plan:
    """The rules of category-factors.yaml applied to one activity. *extra* holds flows a generator
    computed itself (a crop's ammonia, nitrate and phosphate), *diesel* the set of its machines."""
    oid, inputs = act["id"], act.get("inputs") or []
    if oid in factors["technology_of"]:
        return electricity_plan(factors, {}, {factors["technology_of"][oid]: 1.0}, emissions=act.get("emissions"))
    plan = extra or Plan()
    says: dict[str, str] = {}
    unknown = "no inputs, and the source gives greenhouse gases only"

    if oid in factors["fuels"]:
        flow, mj, basis = factors["fuels"][oid]
        energy(plan, factors, flow, mj, f"{basis}. The energy the supply chain itself uses is not counted.")
        says["Energy resources"] = f"{CARRIED}, the net calorific value delivered" + ("; the rest through the inputs" if inputs else "; the energy used by the supply chain not modelled")
    if oid in factors["water"]:
        flow, m3, basis = factors["water"][oid]
        plan.add(factors, "resources", flow, m3, f"Water withdrawal: {basis}.", "own")
        says["Water"] = f"{CARRIED}, the withdrawal; what is evaporated or returned is counted by the user"

    if oid in factors["minerals"]:
        flow, kg, basis = factors["minerals"][oid]
        plan.add(factors, "resources", flow, kg, f"{MINERAL}{basis}.", "own")

    parts: list[str] = []
    lacking: list[str] = []

    def emit(name: str, amount: float, of: str, what: str) -> None:
        particulates(plan, factors, [(name, amount)], f"{what}: {set_text(factors, name, amount, of)}.")
        parts.append(what.lower())
        if factors["sets"][name].get("missing"):
            lacking.append(factors["sets"][name]["missing"])

    if oid in factors["transport"]:
        row = factors["transport"][oid]
        engine = factors["engines"][row["engine"]]
        mj = row["direct_co2"] / row.get("occupancy", 1.0) / engine["kg_co2_per_gj"] * 1000.0
        basis = f"Fuel burnt: direct CO2 {row['direct_co2']} kg" + (f" / occupancy {row['occupancy']}" if "occupancy" in row else "") + f" / {engine['kg_co2_per_gj']} kg CO2 per GJ (IPCC 2006 Table 1.4), {engine['text']}"
        energy(plan, factors, "oil", mj, f"{basis}, as crude of the same energy.", "ipcc-2006")
        says["Energy resources"] = f"{CARRIED}, the fuel burnt; the energy of its supply chain not modelled"
        if "set" in engine:
            emit(engine["set"], mj / engine["mj_per_kg"], f"{basis} / {engine['mj_per_kg']} MJ per kg", "Exhaust")
        else:
            says[CATEGORIES[2]] = f"{NOT}, {engine['no_set']}"

    rules = factors["combustion"].get(oid) or {}
    for item in inputs:
        use = item.get("use")
        rule = rules.get(use) or ([diesel or factors["diesel_default"]] if use == "diesel" else None)
        if rule is None or item["amount"] <= 0:
            continue
        name = rule[0]
        amount = item["amount"] * (rule[1] / 1000.0 if len(rule) > 1 else 1.0)
        of = f"input {use} {item['amount']:g}" + (f" x {rule[1]:g} MJ net" if len(rule) > 1 else "")
        emit(name, amount, of, "Diesel engines" if use == "diesel" else "Combustion")
    if oid in factors["process"]:
        name, amount, basis = factors["process"][oid]
        emit(name, amount, basis, "Process emissions")

    if oid in factors["trace_process"]:
        key = factors["trace_process"][oid]
        ref = f"emep-{key}"
        traces(plan, factors, [(key, 1.0)], factors["sources"][ref]["citation"] + ", per kg.")
        plan.refs.append(ref)

    says.setdefault("Energy resources", f"{INPUTS} only, as far as each carries it" if inputs else f"{NOT}, {unknown}")
    says.setdefault("Water", f"{INPUTS} only, as far as each carries it; own process and cooling water not modelled" if inputs else f"{NOT}, {unknown}")
    if extra is not None and any(e["source"].startswith("Fertiliser ammonia") for e in extra.emissions):
        parts.append("fertiliser ammonia")
    if parts:
        text = f"{CARRIED}, {' and '.join(dict.fromkeys(parts))}"
        if lacking:
            text += f" ({' and '.join(dict.fromkeys(lacking))} not estimated by the source)"
        says[CATEGORIES[2]] = text + ("; the rest through the inputs, any other process dust or gas not modelled" if inputs else "; the supply chain not modelled")
    own = sorted({e["flow"]["name"] for e in act.get("emissions") or [] if e["flow"]["name"] in ("Sulfur dioxide", "Nitrogen oxides", "Ammonia")})
    if own and not parts:
        says[CATEGORIES[2]] = f"{CARRIED}, the {' and '.join(own).lower()} of the process; the rest through the inputs, any other process dust or gas not modelled"
    says.setdefault(CATEGORIES[2], f"{INPUTS} only, as far as each carries it; own process dust and gases not modelled" if inputs else f"{NOT}, {unknown}")
    plan.status = says
    further(plan, act.get("emissions") or [], inputs, unknown)
    return plan


def statement(plan: Plan) -> str:
    """One statement for every YAML scalar style: no colon-space, no space-hash, no quote."""
    text = " ".join(f"{name} {plan.status[name]}." for name in CATEGORIES)
    text = f"{STATEMENT} {text[:-1]} {LAST}"
    assert not re.search(r""": | #|['"\\]""", text), text
    return text


def source_entries(plan: Plan, factors: dict, present: list[dict]) -> list[dict]:
    have = {s.get("citation") for s in present}
    return [{k: v for k, v in factors["sources"][ref].items()} for ref in plan.refs if factors["sources"][ref]["citation"] not in have]


def apply(act: dict, factors: dict, plan: Plan | None = None) -> dict:
    """A generator's activity with the flows, the sources and the statement added (a new dict)."""
    plan = plan or plan_for(act, factors)
    quality = act["data_quality"]
    quality = {**quality, "sources": [*quality["sources"], *source_entries(plan, factors, quality["sources"])], "notes": " ".join([*([quality["notes"].rstrip()] if quality.get("notes") else []), statement(plan)])}
    out: dict = {}
    for key, value in act.items():
        if key == "data_quality":
            emissions = [*(act.get("emissions") or []), *plan.emissions]
            if emissions:
                out["emissions"] = emissions
            if plan.resources:
                out["resources"] = [*(act.get("resources") or []), *plan.resources]
            value = quality
        out[key] = value
    return out


# --- the hand-written files --------------------------------------------------------------------------


def strip(text: str) -> str:
    """The file without what an earlier run added."""
    text = re.sub(rf"^ *{re.escape(BEGIN)}\n.*?^ *{re.escape(END)}\n", "", text, flags=re.DOTALL | re.MULTILINE)
    # the statement may be wrapped, so its own words are matched with any white space between them
    first, last = (r"\s+".join(map(re.escape, s.split())) for s in (STATEMENT, LAST))
    return re.sub(rf"\s+{first}.*?{last}", "", text, flags=re.DOTALL)


def _child(node: yaml.MappingNode, key: str) -> yaml.Node | None:
    return next((v for k, v in node.value if k.value == key), None)


def _key_line(node: yaml.MappingNode, key: str) -> int:
    return next(k.start_mark.line for k, _ in node.value if k.value == key)


def _items(items: list[dict], dash: int) -> list[str]:
    """Block-list lines of *items* with the dash at column *dash*."""
    lines = []
    for item in items:
        pad = " " * dash
        first = True
        for key, value in item.items():
            if isinstance(value, dict):
                value = "{" + f'uuid: {value["uuid"]}, name: "{value["name"]}", categories: [{", ".join(value["categories"])}], unit: {value["unit"]}' + "}"
            elif isinstance(value, str) and key != "licence":
                value = '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
            elif isinstance(value, float) and "." not in repr(value):
                value = repr(value).replace("e", ".0e")  # YAML 1.1 reads 5e-06 as a text
            lines.append(f"{pad}{'- ' if first else '  '}{key}: {value}")
            first = False
    return lines


def rewrite(text: str, factors: dict) -> str:
    """A hand-written file with the flows, sources and statement of every activity."""
    text = strip(text)
    root = yaml.compose(text)
    data = yaml.safe_load(text)
    lines = text.split("\n")
    inserts: list[tuple[int, list[str]]] = []  # (before this line, lines)
    scalars: list[tuple[yaml.ScalarNode, str]] = []

    def after(node: yaml.Node) -> int:
        """The line after the last line of content of a block node."""
        line = node.end_mark.line
        while line > 0 and (not lines[line - 1].strip() or lines[line - 1].lstrip().startswith("#")):
            line -= 1
        return line

    def block(before: int, indent: int, body: list[str]) -> None:
        inserts.append((before, [" " * indent + BEGIN, *body, " " * indent + END]))

    for node, act in zip(_child(root, "activities").value, data["activities"], strict=True):
        plan = plan_for(act, factors)
        indent = node.value[0][0].start_mark.column
        quality = _child(node, "data_quality")
        at = _key_line(node, "data_quality")
        for kind, items in (("emissions", plan.emissions), ("resources", plan.resources)):
            if not items:
                continue
            existing = _child(node, kind)
            if existing is not None:
                dash = existing.value[0].start_mark.column - 2
                block(after(existing), dash, _items(items, dash))
            else:
                block(at, indent, [" " * indent + f"{kind}:", *_items(items, indent)])
        sources = _child(quality, "sources")
        added = source_entries(plan, factors, act["data_quality"]["sources"])
        if added and sources.start_mark.line >= node.start_mark.line:  # an alias shares the list of its anchor
            dash = sources.value[0].start_mark.column - 2
            if sources.value[0].start_mark.line < sources.start_mark.line:  # the first item is itself an alias
                dash = next(len(line) - len(line.lstrip()) for line in lines[sources.start_mark.line:] if line.lstrip().startswith("- "))
            block(after(sources), dash, _items(added, dash))
        notes = _child(quality, "notes")
        if notes is None:
            raise SystemExit(f"{act['id']}: data_quality has no notes to state the categories in")
        if not node.start_mark.line <= notes.start_mark.line:
            raise SystemExit(f"{act['id']}: its notes are an alias of another activity's")
        scalars.append((notes, statement(plan)))

    for notes, says in scalars:
        if notes.style in (">", "|"):
            body = after(notes)
            pad = re.match(r" *", lines[body - 1]).group()
            inserts.append((body, textwrap.wrap(says, 110, initial_indent=pad, subsequent_indent=pad, break_long_words=False, break_on_hyphens=False)))
        else:
            line, column = notes.end_mark.line, notes.end_mark.column - (1 if notes.style else 0)
            lines[line] = f"{lines[line][:column].rstrip()} {says}{lines[line][column:]}"
    # from the bottom up, so that no line number moves; blocks at one line keep their order
    for before, new in reversed(sorted(inserts, key=lambda i: i[0])):
        lines[before:before] = new
    result = "\n".join(lines)
    _verify(data, yaml.safe_load(result), factors)
    return result


def _verify(old: dict, new: dict, factors: dict) -> None:
    """The edit adds what :func:`apply` would and changes nothing else."""
    for before, after in zip(old["activities"], new["activities"], strict=True):
        expected = apply(before, factors)
        for key in {*expected, *after} - {"data_quality"}:
            if expected.get(key) != after.get(key):
                raise SystemExit(f"{before['id']}: the edit of {key} is not what the rules give")
        quality = {k: v for k, v in expected["data_quality"].items() if k != "sources"}
        if quality != {k: v for k, v in after["data_quality"].items() if k != "sources"}:
            raise SystemExit(f"{before['id']}: the edit changed data_quality")


def generated(text: str) -> bool:
    return text.startswith("# GENERATED")


def build(library: Path) -> dict[Path, str]:
    """The hand-written files of lci/open with their categories, by path below *library*."""
    factors, out = load_factors(library), {}
    seen: set[str] = set()
    for path in sorted((library / OPEN).glob("*.yaml")):
        text = path.read_text(encoding="utf-8")
        seen |= set(re.findall(r"^ *- id: \"?([^\s\"]+)", text, flags=re.MULTILINE))
        if not generated(text):
            out[OPEN / path.name] = rewrite(text, factors)
    unknown = {oid for part in ("fuels", "water", "transport", "combustion", "process", "minerals", "technology_of") for oid in factors[part]} - seen
    if unknown:
        raise SystemExit(f"{FACTORS}: rules for no open activity: {', '.join(sorted(unknown))}")
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--library", type=Path, default=Path("."))
    parser.add_argument("--check", action="store_true", help="fail when a hand-written file is stale")
    args = parser.parse_args(argv)
    stale = 0
    for rel, text in build(args.library).items():
        target = args.library / rel
        if target.read_text(encoding="utf-8") == text:
            continue
        if args.check:
            print(f"{rel} is stale: run python3 scripts/open_categories.py --library .", file=sys.stderr)
            stale = 1
        else:
            target.write_text(text, encoding="utf-8", newline="\n")
            print(f"wrote {rel}")
    if not stale:
        print("the flows of the categories beyond climate change are up to date")
    return stale


if __name__ == "__main__":
    sys.exit(main())
