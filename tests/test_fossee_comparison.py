"""Audit the FOSSEE screen and resolve pairs against current plant inventories."""

from pathlib import Path
import runpy

import yaml


HERE = Path(__file__).resolve().parents[1] / "benchmarks/comparisons/fossee-dwsim"


def test_screen_and_coverage():
    records = yaml.safe_load((HERE / "candidates.yaml").read_text())["candidates"]
    by_id = {r["fossee"]: r for r in records}
    assert len(records) == len(by_id) == 75
    assert len({r["process"] for r in records}) == 45
    for r in records:
        assert r["reason"] and r["verdict"] in {"usable", "stoichiometry-only", "not-usable"}
        assert {"scale", "outlet", "stream_t_h", "packages", "reactors", "converged",
                "mass_balance", "recycle", "same_route"} <= r.keys()
    pairs = yaml.safe_load((HERE / "pairs.yaml").read_text())["pairs"]
    assert sorted(p["fossee"] for p in pairs) == sorted(
        n for n, r in by_id.items() if r["verdict"] == "usable"
    )
    for p in pairs:
        r = by_id[p["fossee"]]
        assert all(r[k] == p[k] for k in ("title", "url", "process"))
        assert r["same_route"] and r["recycle"] == "closed"
        assert r["mass_balance"] == "closed" and r["converged"] == "yes"
        assert r["scale"] == "industrial" and r["stream_t_h"] > 0
        assert p["feed"] and p["product"] == r["outlet"] and p["kg_per_kg"] > 0
    assert not (HERE / "reference.json").exists()


def test_resolve_and_explain_stored_results():
    import json

    rows = runpy.run_path(str(HERE / "compare.py"))["compare"]()
    assert rows and all(row["library"] > 0 for row in rows)
    # A subsequent process change must not be blocked by a historic result.
    stored = json.loads((HERE / "comparison.json").read_text())
    assert [row["fossee"] for row in stored] == [row["fossee"] for row in rows]
    assert all(r["explanation"] for r in stored if r["band"] == "large")


def test_verify_component_feed(tmp_path):
    from hashlib import sha256
    from zipfile import ZipFile

    model = tmp_path / "example.dwxmz"
    with ZipFile(model, "w") as archive:
        archive.writestr("case.xml", """<Case>
          <PropertyPackages/>
          <GraphicObjects>
            <Graphic><Name>a</Name><Tag>In</Tag>
              <OutputConnectors><Connector IsAttached="True"/></OutputConnectors></Graphic>
            <Graphic><Name>b</Name><Tag>Out</Tag>
              <InputConnectors><Connector IsAttached="true"/></InputConnectors></Graphic>
          </GraphicObjects>
          <SimulationObjects>
            <Object><Name>a</Name><Type>MaterialStream</Type><Calculated>true</Calculated>
              <Phases><Phase><Properties><massflow>1</massflow></Properties>
                <Compounds><Compound><Name>A</Name><MassFraction>0.8</MassFraction></Compound></Compounds>
              </Phase></Phases></Object>
            <Object><Name>b</Name><Type>MaterialStream</Type><Calculated>true</Calculated>
              <Phases><Phase><Properties><massflow>1</massflow></Properties></Phase></Phases></Object>
          </SimulationObjects>
        </Case>""")
    record = dict(fossee=1, packages=[], outlet="Out", stream_t_h=3.6,
                  mass_balance="closed", converged="yes")
    pair = dict(feed="In", feed_basis="A component", kg_per_kg=0.8)
    verify = runpy.run_path(str(HERE / "verify.py"))["verify"]
    verify(model, {sha256(model.read_bytes()).hexdigest(): record}, {1: pair})
