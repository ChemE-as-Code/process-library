"""Phase-2 planning gate. Run with cheme run scripts/brief.py.

The target is a process folder (ADR 0082) or a standalone docs/discovery/*.md (ADR 0085).
"""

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


class HeaderLoader(yaml.SafeLoader):
    """Reject conflicting declarations instead of silently keeping the last."""

    def construct_mapping(self, node, deep=False):
        fields = super().construct_mapping(node, deep)
        require(len(fields) == len(node.value), "duplicate header key")
        return fields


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


def check_identity(config):
    author, issue = config.get("author"), config.get("issue")
    require(
        type(issue) is int and issue > 0 and isinstance(author, str) and re.fullmatch(AGENT, author),
        "invalid issue or author",
    )
    return author, issue


def check_findings(data, author, states):
    """Validate the findings and return the gaps they name, open scope questions included."""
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
        if states:
            require(state == states[key], f"header disagrees on {key}")
    gaps.extend(data["open"])
    return gaps


def verdict(agent, gaps, kind):
    if gaps:
        return NO, kind + ", " + ", ".join(gaps)
    return f"Design brief accepted by agent {agent} against the phase-2 checklist. Not a design review.", kind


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
    if findings is None and not record.exists():
        details = [kind, "no record"]
        if meta:
            details.extend(f"{k} {v}" for k, v in meta["items"].items() if v != "present")
        if missing:
            details.append("missing sections " + ", ".join(missing))
        return NO, ", ".join(details)
    require(isinstance(config, dict), "declare brief in process.yaml")
    author, issue = check_identity(config)
    if meta:
        require(type(meta.get("issue")) is int and meta["issue"] == issue, "issue mismatch")
    identity = {"process": manifest["id"], "issue": issue, "author": author}
    if findings is None:
        data = json.loads(record.read_text())
        require(
            isinstance(data, dict) and data.get("sha256") == hashlib.sha256(raw).hexdigest(),
            "brief changed or record invalid",
        )
        require(data.get("brief") == identity, "brief identity changed")
        data = data.get("findings")
    else:
        data = findings
    gaps = check_findings(data, author, meta and meta["items"])
    if missing:
        gaps.append("missing sections " + ", ".join(missing))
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
    return verdict(data["agent"], gaps, kind)


def split_standalone(raw):
    """Return the header fields and the exact bytes below the front matter."""
    match = re.match(rb"---\r?\n(.*?\n)---\r?\n", raw, flags=re.S)
    require(match, "missing or broken front matter")
    meta = yaml.load(match[1].decode(), Loader=HeaderLoader)
    require(isinstance(meta, dict) and meta.get("stage") == STAGE, "unknown design brief template")
    require(meta.get("gate") in ("unaccepted", "accepted"), "invalid gate")
    states = meta.get("items")
    require(isinstance(states, dict) and states.keys() == ITEMS.keys(), "invalid checklist")
    require(all(s in ("present", "absent", "unchecked") for s in states.values()), "invalid item state")
    return meta, raw[match.end():]


def evaluate_standalone(path, findings=None):
    """The same gate for a brief without a process folder. Its front matter carries the record.

    The hash covers the body alone, so a header edit keeps the record. The header's own
    identity, item states and gate must still agree with it. Headings are not required:
    discovery briefs predate the eight-section template (ADR 0083).
    """
    meta, body = split_standalone(path.read_bytes())
    require(body.strip(), "empty brief")
    record = meta.get("acceptance")
    if findings is None and record is None:
        require(meta["gate"] == "unaccepted", "accepted without a record")
        gaps = [f"{k} {v}" for k, v in meta["items"].items() if v != "present"]
        return verdict(None, ["no record", *gaps], "standalone")
    author, issue = check_identity(meta)
    require(path.name.startswith(f"{issue}-"), "issue mismatch")
    identity = {"document": path.name, "issue": issue, "author": author}
    digest = hashlib.sha256(body).hexdigest()
    if findings is None:
        require(
            isinstance(record, dict) and set(record) == {"brief", "sha256", "findings"},
            "invalid record",
        )
        require(record["sha256"] == digest, "brief changed or record invalid")
        require(record["brief"] == identity, "brief identity changed")
        findings, write = record["findings"], False
    else:
        write = True
    gaps = check_findings(findings, author, meta["items"])
    gate = "unaccepted" if gaps else "accepted"
    if write:
        meta["gate"] = gate
        meta["acceptance"] = {"brief": identity, "sha256": digest, "findings": findings}
        header = yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=100)
        path.write_bytes(b"---\n" + header.encode() + b"---\n" + body)
    else:
        require(meta["gate"] == gate, "header disagrees with findings")
    return verdict(findings["agent"], gaps, "standalone")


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
    parser.add_argument("target", type=Path, help="process folder, or standalone brief (*.md)")
    parser.add_argument("findings", type=Path, nargs="?")
    args = parser.parse_args()
    if bool(args.findings) != (args.command == "write"):
        parser.error("write requires a findings JSON file, check takes only a target")
    try:
        data = json.loads(args.findings.read_text()) if args.findings else None
        require(not args.findings or isinstance(data, dict), "expected findings object")
        if args.target.suffix == ".md":
            message, reason = evaluate_standalone(args.target, data)
        else:
            manifest = yaml.safe_load((args.target / "process.yaml").read_text())
            message, reason = evaluate(args.target, manifest, data)
    except (ValueError, OSError, yaml.YAMLError, KeyError) as error:
        parser.error(f"{NO}: {error}")
    print(message, "-", reason)
    return 0 if message != NO or args.findings else 1


if __name__ == "__main__":
    raise SystemExit(main())
