"""Phase-2 planning gate. Run with cheme run scripts/brief.py."""

import argparse
import hashlib
import json
import re
from pathlib import Path

import yaml

ITEMS = {
    "capacity_basis": "Capacity/basis",
    "feeds": "Feeds",
    "product_grade_state": "Product grade/state",
    "route": "Route",
    "boundary": "Boundary",
    "assumptions": "Assumptions",
    "comparison": "Comparison",
    "target": "Target",
}
RECORD = "brief-acceptance.json"
STAGE = "design-brief/v1"
NO = "Design brief unaccepted (phase-2 checklist)"
AGENT = r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def inspect_design(text):
    """Return front matter and structurally missing sections. Never infer evidence."""
    if not text.startswith("---\n"):
        require(not re.search(r"(?m)^stage: *design-brief", text), "broken front matter")
        return None, []
    header, separator, body = text[4:].partition("\n---\n")
    require(separator, "broken front matter")
    meta = yaml.safe_load(header)
    require(isinstance(meta, dict) and meta.get("stage") == STAGE, "unknown design brief template")
    require(
        meta.get("gate") in ("unaccepted", "accepted")
        and re.search(r"(?m)^gate: (unaccepted|accepted)$", header),
        "invalid gate",
    )
    states = meta.get("items")
    require(isinstance(states, dict), "missing item states")
    different = sorted(map(str, ITEMS.keys() ^ states.keys()))
    require(not different, "check header keys: " + ", ".join(different))
    parts = re.split(r"(?m)^## (.+)$", re.sub(r"<!--.*?-->", "", body, flags=re.S))
    headings = parts[1::2]
    sections = dict(zip(headings, parts[2::2]))
    missing = []
    for key, title in ITEMS.items():
        require(states[key] in ("present", "absent", "unchecked"), f"invalid state for {key}")
        if headings.count(title) != 1 or not sections[title].strip():
            missing.append(key)
    return meta, missing


def evaluate(folder, manifest, findings=None):
    """Recompute on every read. Only an explicit write supplies new findings."""
    path = folder / "DESIGN.md"
    raw = path.read_bytes()
    text = raw.decode().replace("\r\n", "\n")
    meta, missing = inspect_design(text)
    kind = "templated" if meta else "free-form"
    require(text.strip(), "empty brief")
    require(isinstance(manifest, dict) and manifest.get("id"), "invalid manifest")
    config = manifest.get("brief")
    record = folder / RECORD

    def unverified(reason):
        details = [kind, reason]
        if meta:
            details.extend(f"{k} {v}" for k, v in meta["items"].items() if v != "present")
        if missing:
            details.append("missing sections " + ", ".join(missing))
        return NO, ", ".join(details)

    if findings is None and not record.exists():
        return unverified("no record")
    require(isinstance(config, dict), "declare brief in process.yaml")
    author, issue = config.get("author"), config.get("issue")
    require(
        type(issue) is int and issue > 0 and isinstance(author, str) and re.fullmatch(AGENT, author),
        "invalid issue or author",
    )
    if meta:
        require(type(meta.get("issue")) is int and meta["issue"] == issue, "issue mismatch")
    identity = {"process": manifest["id"], "issue": issue, "author": author}
    if findings is None:
        data = json.loads(record.read_text())
        if not isinstance(data, dict) or data.get("sha256") != hashlib.sha256(raw).hexdigest():
            return unverified("brief changed or record invalid")
        require(data.get("brief") == identity, "brief identity changed")
        data = data.get("findings")
    else:
        data = findings
    require(
        isinstance(data, dict)
        and set(data) == {"agent", "items", "consistency", "sources", "open", "deferred"},
        "expected agent, items, consistency, sources, open and deferred",
    )
    agent = data["agent"]
    require(
        isinstance(agent, str) and re.fullmatch(AGENT, agent) and agent.casefold() != author.casefold(),
        "name an independent agent",
    )
    gaps = []
    for field in ("consistency", "sources"):
        check = data[field]
        require(
            isinstance(check, dict)
            and set(check) == {"confirmed", "evidence"}
            and isinstance(check["confirmed"], bool)
            and isinstance(check["evidence"], str)
            and check["evidence"].strip(),
            f"document {field}",
        )
        if not check["confirmed"]:
            gaps.append(f"{field} unconfirmed")
    for field in ("open", "deferred"):
        require(
            isinstance(data[field], list) and all(isinstance(s, str) and s.strip() for s in data[field]),
            f"invalid {field} list",
        )
    items = data["items"]
    require(isinstance(items, dict) and items.keys() == ITEMS.keys(), "expected all eight items")
    for key, item in items.items():
        require(isinstance(item, dict) and set(item) == {"state", "evidence"}, f"invalid {key}")
        state, evidence = item["state"], item["evidence"]
        require(
            state in ("present", "absent", "unchecked")
            and isinstance(evidence, str)
            and (state == "unchecked" or evidence.strip()),
            f"invalid state or missing evidence for {key}",
        )
        if state != "present":
            gaps.append(f"{key} {state}")
        if meta:
            require(state == meta["items"][key], f"header disagrees on {key}")
    if missing:
        gaps.append("missing sections " + ", ".join(missing))
    gaps.extend(data["open"])
    gate = "unaccepted" if gaps else "accepted"
    if findings is not None:
        if meta and meta["gate"] != gate:
            raw = re.sub(
                rb"(?m)^gate: (accepted|unaccepted)(?=\r?$)", b"gate: " + gate.encode(), raw, count=1
            )
            path.write_bytes(raw)
        output = {"brief": identity, "sha256": hashlib.sha256(raw).hexdigest(), "findings": data}
        record.write_text(json.dumps(output, indent=2) + "\n")
    elif meta:
        require(meta["gate"] == gate, "header disagrees with findings")
    if gaps:
        return NO, kind + ", " + ", ".join(gaps)
    return f"Design brief accepted by agent {agent} against the phase-2 checklist. Not a design review.", kind


def label(folder, manifest):
    if "brief" not in manifest and not (folder / RECORD).exists():
        return None
    try:
        return evaluate(folder, manifest)[0]
    except (ValueError, OSError, yaml.YAMLError):
        return NO


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["check", "write"])
    parser.add_argument("folder", type=Path)
    parser.add_argument("findings", type=Path, nargs="?")
    args = parser.parse_args()
    if bool(args.findings) != (args.command == "write"):
        parser.error("write requires a findings JSON file, check takes only a folder")
    try:
        manifest = yaml.safe_load((args.folder / "process.yaml").read_text())
        data = json.loads(args.findings.read_text()) if args.findings else None
        require(not args.findings or isinstance(data, dict), "expected findings object")
        message, reason = evaluate(args.folder, manifest, data)
    except (ValueError, OSError, yaml.YAMLError, KeyError) as error:
        parser.error(f"{NO}: {error}")
    print(message, "-", reason)
    return 0 if message != NO or args.findings else 1


if __name__ == "__main__":
    raise SystemExit(main())
