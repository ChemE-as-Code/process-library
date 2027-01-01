"""Attribution of openly licensed datasets the processes cite (CLAUDE.md, *Sources and licences*):
every process folder that cites the Port of Rotterdam cluster dataset (TU Delft, CC BY 4.0) carries
a NOTICE.md with its attribution, an acceptance item of the tracker #1887."""

from __future__ import annotations

from pathlib import Path

KIT = Path(__file__).resolve().parents[1]
ROTTERDAM = "10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545"


def test_every_process_citing_the_rotterdam_dataset_attributes_it():
    citing = set()
    for path in KIT.glob("processes/*/**/*"):
        if path.suffix in {".md", ".yaml"} and path.name != "NOTICE.md" and "build" not in path.parts:
            if ROTTERDAM in path.read_text(encoding="utf-8"):
                citing.add(path.relative_to(KIT / "processes").parts[0])
    assert {"mtbe-tba-1", "isobutene-tba-1", "toluene-disproportionation-1"} <= citing
    for name in sorted(citing):
        notice = KIT / "processes" / name / "NOTICE.md"
        assert notice.is_file(), name
        text = notice.read_text(encoding="utf-8")
        assert ROTTERDAM in text and "CC BY 4.0" in text, name
