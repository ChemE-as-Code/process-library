"""Registry v2 (grades, properties, checks), the family taxonomy and the coverage roadmap."""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

import pytest
import yaml
from jsonschema import Draft202012Validator

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))

import build_catalog  # noqa: E402
import build_lci  # noqa: E402
import registry as reg  # noqa: E402

FIXTURES = KIT / "tests" / "fixtures"
LIBRARY = FIXTURES / "library"
REGISTRY = KIT / "chemicals" / "chemicals.yaml"
ASU_MANIFEST = KIT / "processes" / "asu-1" / "process.yaml"

#: The registry as it was before v2 (main, 2026-10-24): the migration keeps every identity field.
V1 = [
    {"slug": "air", "name": "Air", "kind": "mixture"},
    {"slug": "argon", "name": "Argon", "kind": "substance", "formula": "Ar", "cas": "7440-37-1", "chebi": "CHEBI:49475", "inchikey": "XKRFYHLGVUSROY-UHFFFAOYSA-N"},
    {"slug": "carbon-dioxide", "name": "Carbon dioxide", "kind": "substance", "formula": "CO2", "cas": "124-38-9", "chebi": "CHEBI:16526", "inchikey": "CURLTUGMZLYLDI-UHFFFAOYSA-N"},
    {"slug": "cooling-water", "name": "Cooling water", "kind": "utility"},
    {"slug": "electricity", "name": "Electricity", "kind": "utility"},
    {"slug": "nitrogen", "name": "Nitrogen", "kind": "substance", "formula": "N2", "cas": "7727-37-9", "chebi": "CHEBI:17997", "inchikey": "IJGRMHOSHXDMSA-UHFFFAOYSA-N"},
    {"slug": "oxygen", "name": "Oxygen", "kind": "substance", "formula": "O2", "cas": "7782-44-7", "chebi": "CHEBI:15379", "inchikey": "MYMOFIZGZYHOMD-UHFFFAOYSA-N"},
    {"slug": "water", "name": "Water", "kind": "substance", "formula": "H2O", "cas": "7732-18-5", "chebi": "CHEBI:15377", "inchikey": "XLYOFNOQVPJJNP-UHFFFAOYSA-N"},
]


def _yaml(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def _validator(name: str) -> Draft202012Validator:
    return Draft202012Validator(_json(KIT / "schemas" / name))


@pytest.fixture
def library(tmp_path: Path) -> Path:
    copy = tmp_path / "library"
    shutil.copytree(LIBRARY, copy)
    return copy


def _edit(path: Path, change) -> None:
    data = _yaml(path)
    change(data)
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")


# --- schema and migration --------------------------------------------------------------------


@pytest.mark.parametrize("path", [REGISTRY, LIBRARY / "chemicals" / "chemicals.yaml"], ids=["library", "fixture"])
def test_registries_match_the_v2_schema_and_pass_the_checks(path: Path) -> None:
    data = _yaml(path)
    assert data["schema"] == "cheme-as-code/chemicals/v2"
    assert list(_validator("chemicals.schema.json").iter_errors(data)) == []
    assert reg.check(reg.load(data)) == []


def test_a_v1_registry_still_validates() -> None:
    assert list(_validator("chemicals.schema.json").iter_errors({"schema": "cheme-as-code/chemicals/v1", "chemicals": V1})) == []


def test_migration_keeps_every_v1_entry_and_identity_field() -> None:
    chemicals = reg.load(_yaml(REGISTRY)).chemicals
    for old in V1:
        new = chemicals[old["slug"]]
        assert {k: new[k] for k in old} == old


def test_every_substance_property_has_a_unit_and_a_source() -> None:
    for slug, chem in reg.load(_yaml(REGISTRY)).chemicals.items():
        entries = [chem.get("properties") or {}, *((g.get("properties") or {}) for g in chem.get("grades", []))]
        for properties in entries:
            for name, prop in properties.items():
                assert prop["unit"] and len(prop["source"]) > 3, (slug, name)
        if chem["kind"] == "substance":
            assert {"molar_mass", "elemental_composition", "carbon_content"} <= set(chem["properties"]), slug
    # the standard chemical exergy (exergy allocation) is not yet given for the substances added
    # for issue #251; the v1 substances keep theirs
    chemicals = reg.load(_yaml(REGISTRY)).chemicals
    for entry in V1:
        if entry["kind"] == "substance":
            assert "standard_chemical_exergy" in chemicals[entry["slug"]]["properties"], entry["slug"]


def test_registry_identifiers_are_unique() -> None:
    """A CAS RN, InChIKey, ChEBI id or PubChem CID names one registry entry."""
    for field in ("cas", "inchikey", "chebi", "pubchem_cid"):
        owners: dict[str, list[str]] = {}
        for slug, chem in reg.load(_yaml(REGISTRY)).chemicals.items():
            if chem.get(field) is not None:
                owners.setdefault(str(chem[field]), []).append(slug)
        assert {k: v for k, v in owners.items() if len(v) > 1} == {}, field


def test_laurolactam_and_pa12_have_distinct_identities() -> None:
    # chemicals 1.5.2 resolves the polymer CAS to the monomer (#1509).
    chemicals = reg.load(_yaml(REGISTRY)).chemicals
    lactam, polymer = chemicals["laurolactam"], chemicals["polyamide-12"]
    assert lactam["formula"] == polymer["formula"] == "C12H23NO"
    assert lactam["cas"] == "947-04-6"
    assert polymer["cas"] == "25038-74-8"
    assert lactam["inchikey"] and not polymer.get("inchikey")


def test_every_identified_substance_has_a_formula_and_cas() -> None:
    for slug, chem in reg.load(_yaml(REGISTRY)).chemicals.items():
        if chem.get("inchikey") or chem.get("chebi") or chem.get("pubchem_cid"):
            assert chem["kind"] == "substance" and chem.get("formula") and chem.get("cas"), slug


#: Entries where the chemicals package (1.5.2) is known to disagree with the registry, each
#: checked against PubChem when added (issue #251): the package lists CAS 10039-54-0 with the
#: 1:1 salt H5NO5S, while the CAS names bis(hydroxylammonium) sulfate H8N2O6S (PubChem CID 24846).
#: Polymers (docs/registry.md, Polymers) carry the polymer's CAS and the repeat-unit formula, which
#: the package cannot confirm: it resolves polyethylene's CAS 9002-88-4 to the monomer ethene and
#: polystyrene's CAS 9003-53-6 to the monomer styrene (InChIKey PPBRXRYQALVLMV-UHFFFAOYSA-N), and
#: does not hold those of polypropylene (9003-07-0) or PET (25038-59-9); each CAS is checked
#: against the ChEBI polymer entry instead (EBI OLS, 2026-11-05; polystyrene, CHEBI:53276,
#: 2026-11-19). pvc-1 (#461) added two more: the package resolves polyvinyl chloride's CAS
#: 9002-86-2 to the monomer vinyl chloride and polyvinyl alcohol's 9002-89-5 to ethenol; checked
#: against CHEBI:53243 and CHEBI:17246 (EBI OLS, 2026-11-19). polyamide-66-1 (#521) added
#: polyamide 66: the package does not hold its CAS 32131-17-2 ("not in the database", chemicals
#: 1.5.2), and ChEBI has no entry for it (EBI OLS, 2026-11-19); the CAS is checked against
#: Wikipedia's Nylon 66 infobox and PubChem Substance records instead. polyamide-6-1 (#671) added
#: polyamide 6: the package does not hold its CAS 25038-54-4 ("not in the database", chemicals
#: 1.5.2); checked against CHEBI:82519 (Nylon 6), which cross-references it (EBI OLS, 2026-12-03).
#: allyl-chloride-1 (#1428) added 1,3-dichloropropene: its CAS 542-75-6 names the cis/trans
#: mixture, which PubChem gives the unspecified InChIKey UOORRWUZONOOLO-UHFFFAOYSA-N (CID 24883,
#: PUG REST, 2026-12-10); the package resolves the CAS to the trans isomer's key
#: (UOORRWUZONOOLO-OWOJBTEDSA-N, the CAS of which is 10061-02-6).
#: tris-hydrochloride-1 (#1404) added tromethamine hydrochloride: the package does not hold its CAS
#: 1185-53-1 ("not in the database", chemicals 1.5.2); CAS, InChIKey and formula are those of PubChem
#: CID 93573 (chemicals/chemicals.yaml).
#: penicillin-g-1 (#1863) added benzylpenicillin potassium: the package holds the free acid only and
#: resolves the salt's CAS 113-98-4 by name to it (61-33-6, C16H18N2O4S,
#: JGSARLDLIJGVTE-MBNYWOFBSA-N, chemicals 1.5.2), while the salt's own InChIKey is in no index of
#: it ("a valid InChI Key ... is not in the database", which raises instead of returning nothing).
#: The CAS, the formula C16H17KN2O4S and the InChIKey IYNDLOXRXUOGIU-LQDWTQKMSA-M are those of
#: PubChem CID 23664709 (PUG REST, 2026-12-16).
#: propylene-glycol-methyl-ether-1 (#1888) added dipropylene glycol methyl ether: its CAS 34590-94-8
#: names the isomer mixture, which PubChem gives the main isomer's key WGYZMNBUZFHYRX-UHFFFAOYSA-N
#: (CID 25484, PUG REST, 2026-12-18); the package resolves the CAS to the minor isomer
#: 2-(2-methoxypropoxy)propan-1-ol (CUDYYMUUJHLCGZ-UHFFFAOYSA-N, CID 25485, chemicals 1.5.2).
#: polyester-polyols-1 (#1511) added polyester polyol, poly(ethylene-co-butylene adipate): the package
#: resolves its CAS 26570-73-0 to the mixture of the three monomers (LBXDJRWWKSGUOY-UHFFFAOYSA-N);
#: checked against PubChem Substance records (PUG REST, 2026-12-24).
#: phosphorus-pentasulfide-1 (#1457) added phosphorus pentasulfide as the molecule P4S10: PubChem
#: gives CID 14817 (P4S10, CYQAYERJWZKYML-UHFFFAOYSA-N) the trade product's CAS 1314-80-3 (PUG REST,
#: 2026-12-24); the package resolves that CAS to the empirical P2S5 (HWVAJUNEPOKXLF-UHFFFAOYSA-N,
#: CID 16136710) and holds P4S10 under CAS 12066-62-5 (chemicals 1.5.2).
#: 1-naphthol-1 (#1497) added tetralin hydroperoxide: the package recognises its CAS 771-29-9 as valid
#: but holds no record for it (chemicals 1.5.2). The CAS, the formula C10H12O2 and the InChIKey
#: YWBMNCRJFZGXJY-UHFFFAOYSA-N are those of PubChem CID 69866 (PUG REST, 2026-12-27).
# Paraformaldehyde is a chain distribution, recorded per CH2O repeat (ICSC 0767).
# chemicals 1.5.2 lacks CAS 6869-07-4. Check the PubChem CID 96416 identity directly below.
CHEMICALS_PACKAGE_EXCEPTIONS = {"1-3-dichloropropene", "benzylpenicillin-potassium", "cocarboxylase-tetrahydrate", "dipropylene-glycol-methyl-ether", "hydrazodiisobutyronitrile", "hydroxylammonium-sulfate", "phosphorus-pentasulfide", "paraformaldehyde", "polyamide-12", "polyamide-6", "polyamide-66", "polybutadiene", "polycarbonate", "polyester-polyol", "polyethylene", "polyethylene-terephthalate", "polymethyl-methacrylate", "polypropylene", "polystyrene", "polyvinyl-alcohol", "polyvinyl-chloride", "tetralin-hydroperoxide", "tromethamine-hydrochloride"}


def test_aibn_intermediate_identity() -> None:
    intermediate = reg.load(_yaml(REGISTRY)).chemicals["hydrazodiisobutyronitrile"]
    assert intermediate["cas"] == "6869-07-4"
    assert intermediate["inchikey"] == "HOSVESHQDSFAST-UHFFFAOYSA-N"
    assert intermediate["formula"] == "C8H14N4"


def test_registry_identities_agree_with_the_chemicals_package() -> None:
    """CAS <-> InChIKey and formula against the offline database of the `chemicals` package
    (Caleb Bell; a dev dependency of core, skipped where it is not installed)."""
    identifiers = pytest.importorskip("chemicals.identifiers")
    elements = pytest.importorskip("chemicals.elements")
    problems = []
    for slug, chem in reg.load(_yaml(REGISTRY)).chemicals.items():
        if chem["kind"] != "substance" or not chem.get("cas") or slug in CHEMICALS_PACKAGE_EXCEPTIONS:
            continue
        try:
            found = identifiers.search_chemical(chem["cas"])
        except Exception as failure:  # noqa: BLE001 - the package raises a bare Exception
            problems.append(f"{slug}: CAS {chem['cas']} not found ({failure})")
            continue
        if chem.get("inchikey") and found.InChI_key != chem["inchikey"]:
            problems.append(f"{slug}: CAS {chem['cas']} is {found.InChI_key} in the package, not {chem['inchikey']}")
        if chem.get("inchikey") and identifiers.search_chemical(f"InChIKey={chem['inchikey']}").CASs != chem["cas"]:
            problems.append(f"{slug}: InChIKey {chem['inchikey']} is not CAS {chem['cas']} in the package")
        if chem.get("formula") and elements.simple_formula_parser(found.formula) != elements.simple_formula_parser(chem["formula"]):
            problems.append(f"{slug}: formula {chem['formula']} differs from the package's {found.formula}")
    assert problems == []


def test_no_price_without_an_open_source() -> None:
    """No prices yet: every one must name its open source, year, currency and region (schema)."""
    for chem in reg.load(_yaml(REGISTRY)).chemicals.values():
        for properties in [chem.get("properties") or {}, *((g.get("properties") or {}) for g in chem.get("grades", []))]:
            assert "price" not in properties


def test_air_composition_names_registry_chemicals_and_sums_to_100() -> None:
    air = reg.load(_yaml(REGISTRY)).chemicals["air"]
    components = air["composition"]["components"]
    assert {c["chemical"] for c in components} == {"nitrogen", "oxygen", "argon", "carbon-dioxide"}
    assert sum(c["value"] for c in components) == pytest.approx(100.0, abs=0.01)


# --- build-time checks -----------------------------------------------------------------------


@pytest.mark.parametrize(("cas", "valid"), [("7732-18-5", True), ("7782-44-7", True), ("1333-74-0", True), ("7732-18-4", False), ("124-38-0", False)])
def test_cas_check_digit(cas: str, valid: bool) -> None:
    assert reg.cas_valid(cas) is valid


@pytest.mark.parametrize(
    ("key", "problem"),
    [
        ("XLYOFNOQVPJJNP-UHFFFAOYSA-N", None),
        ("XLYOFNOQVPJJNP-UHFFFAOYNA-N", "not a standard InChIKey"),
        ("XLYOFNOQVPJJNP-UHFFFAOYSA", "14-10-1"),
    ],
)
def test_inchikey_format(key: str, problem: str | None) -> None:
    found = reg.inchikey_problem(key)
    assert found is None if problem is None else problem in found


def test_molar_mass_and_composition_follow_the_formula() -> None:
    assert reg.molar_mass("CO2") == pytest.approx(44.009, abs=1e-3)
    assert reg.mass_fractions("CH4")["C"] == pytest.approx(0.7487, abs=1e-4)
    with pytest.raises(ValueError):
        reg.parse_formula("Ca(OH)2")


@pytest.mark.parametrize(
    ("change", "message"),
    [
        (lambda c: c["oxygen"].update(cas="7782-44-8"), "CAS 7782-44-8 fails its check digit"),
        (lambda c: c["oxygen"].update(inchikey="MYMOFIZGZYHOMD-UHFFFAOYNA-N"), "not a standard InChIKey"),
        (lambda c: c["oxygen"]["properties"]["molar_mass"].update(value=32.5), "molar_mass 32.5"),
        (lambda c: c["carbon-dioxide"]["properties"]["carbon_content"].update(value=0.3), "carbon_content 0.3"),
        (lambda c: c["carbon-dioxide"]["properties"]["elemental_composition"].update(value={"C": 0.5, "O": 0.5}), "elemental_composition of C, O"),
        (lambda c: c["air"]["composition"]["components"][0].update(value=70), "sums to"),
        (lambda c: c["air"]["composition"]["components"][0].update(chemical="xenon"), "unknown chemical 'xenon'"),
        (lambda c: c["nitrogen"]["grades"][1]["crosswalk"].update(ecoinvent=["oxygen, liquid"]), "belongs to more than one entry"),
        (lambda c: c["nitrogen"]["grades"].append(dict(c["nitrogen"]["grades"][0])), "appears twice"),
    ],
)
def test_registry_checks_find_the_problem(change, message: str) -> None:
    data = _yaml(REGISTRY)
    change({c["slug"]: c for c in data["chemicals"]})
    problems = reg.check(reg.load(data))
    assert any(message in p for p in problems), problems


def test_flow_grades_must_name_a_known_grade() -> None:
    data = _yaml(REGISTRY)
    data["flow_grades"]["asu-1/product:LOX"] = "oxygen/lox-unknown"
    assert any("unknown grade oxygen/lox-unknown" in p for p in reg.check(reg.load(data)))


def test_a_registry_problem_fails_the_catalog_build(library: Path, tmp_path: Path) -> None:
    _edit(library / "chemicals" / "chemicals.yaml", lambda d: d["chemicals"][2].update(cas="1333-74-1"))
    report = build_catalog.build(library, tmp_path / "out", None, commit="fixture")
    assert any("fails its check digit" in e for e in report.errors)
    report = build_lci.build(library, tmp_path / "lci", "0.1.0", commit="fixture")
    assert any("fails its check digit" in e for e in report.errors)


# --- grades ----------------------------------------------------------------------------------


def test_asu_products_are_four_distinct_grades_without_touching_its_manifest() -> None:
    products = reg.load(_yaml(REGISTRY))
    manifest = _yaml(ASU_MANIFEST)
    resolved = {}
    for item in manifest["chemistry"]["outputs"]:
        slug, grade, problem = reg.flow_grade(products, "asu-1", item)
        assert problem is None
        if item["role"] in ("main-product", "co-product"):
            resolved[item["inventory_key"]] = f"{slug}/{grade}"
    assert resolved == {
        "product:GOXP": "oxygen/gox-30barg-99.5",
        "product:GANP": "nitrogen/gan-8barg-10ppm",
        "product:LOX": "oxygen/lox",
        "product:LIN": "nitrogen/lin",
    }
    # the emissions stay at the substance
    assert reg.flow_grade(products, "asu-1", {"chemical": "nitrogen", "inventory_key": "emission:N2"})[1] is None


def test_mass_and_exergy_allocation_follow_from_registry_data() -> None:
    """ASU-1's mass and exergy shares from its product amounts and the registry grades' sourced
    exergies; economic allocation needs registry prices, of which there are none yet."""
    products = reg.load(_yaml(REGISTRY))
    amounts = {"oxygen/gox-30barg-99.5": 20860.0, "nitrogen/gan-8barg-10ppm": 12510.0, "oxygen/lox": 470.0, "nitrogen/lin": 470.0}
    weights = {ref: amount * products.properties(*reg.split(ref))["exergy"]["value"] for ref, amount in amounts.items()}
    share = weights["oxygen/gox-30barg-99.5"] / sum(weights.values())
    assert share == pytest.approx(0.70, abs=0.01)  # the study's 0.701 (flowsheet exergies)
    assert amounts["oxygen/gox-30barg-99.5"] / sum(amounts.values()) == pytest.approx(0.608, abs=1e-3)
    assert all("price" not in products.properties(*reg.split(ref)) for ref in amounts)


def test_economic_allocation_without_a_price_says_the_registry_has_none() -> None:
    """With no price in the study or the dataset, economic allocation fails and says that the
    export takes no registry price (docs/registry.md, Missing prices), rather than guessing."""
    dataset = {"exchanges": [
        {"key": "product:A", "type": "product", "amount": 10.0, "unit": "kg"},
        {"key": "product:B", "type": "product", "amount": 10.0, "unit": "kg"},
    ]}
    with pytest.raises(build_lci.BuildError, match="no price of A in the study or the dataset, and the export takes no registry price"):
        build_lci.shares(dataset, {"method": "economic"}, "p")
    assert build_lci.shares(dataset, {"method": "economic", "prices": {"A": 3.0, "B": 1.0}}, "p")["product:A"] == pytest.approx(0.75)


def test_grade_exergy_is_chemical_plus_physical() -> None:
    """The gas grades' exergy: Szargut's chemical exergy per kg plus the physical exergy, which for
    a gas at T0 is close to the ideal-gas R T0 ln(p/p0) / M (the registry uses NIST real-fluid h, s)."""
    import math

    products = reg.load(_yaml(REGISTRY))
    for ref, pressure in (("oxygen/gox-30barg-99.5", 31.01325), ("nitrogen/gan-8barg-10ppm", 9.01325)):
        slug, grade = reg.split(ref)
        props = products.properties(slug, grade)
        molar = props["molar_mass"]["value"] / 1000
        ideal = props["standard_chemical_exergy"]["value"] / molar + 8.314462618 * 298.15 * math.log(pressure / 1.01325) / molar / 1000
        assert props["exergy"]["value"] == pytest.approx(ideal, rel=0.01)


@pytest.mark.parametrize(
    ("item", "mapped", "expected"),
    [
        ({"chemical": "oxygen/lox", "inventory_key": "product:X"}, None, ("oxygen", "lox", None)),
        ({"chemical": "oxygen"}, None, ("oxygen", None, None)),
        ({"chemical": "oxygen", "inventory_key": "product:X"}, "oxygen/lox", ("oxygen", "lox", None)),
        ({"chemical": "oxygen/lox", "inventory_key": "product:X"}, "oxygen/lox", ("oxygen", "lox", None)),
        ({"chemical": "oxygen/gox-30barg-99.5", "inventory_key": "product:X"}, "oxygen/lox", ("oxygen", "gox-30barg-99.5", "names grade")),
        ({"chemical": "nitrogen", "inventory_key": "product:X"}, "oxygen/lox", ("nitrogen", None, "but the flow is nitrogen")),
        ({"chemical": "oxygen/vapour"}, None, ("oxygen", "vapour", "unknown grade oxygen/vapour")),
    ],
)
def test_flow_grade_resolution(item: dict, mapped: str | None, expected: tuple) -> None:
    products = reg.load(_yaml(REGISTRY))
    if mapped:
        products.flow_grades["p/product:X"] = mapped
    slug, grade, problem = reg.flow_grade(products, "p", item)
    assert (slug, grade) == expected[:2]
    assert (problem is None) if expected[2] is None else (expected[2] in problem)


def _grade_the_fixture_hydrogen(library: Path) -> None:
    def change(data):
        for group in ("outputs", "inputs"):
            for item in data["chemistry"].get(group, []):
                if item["chemical"] == "hydrogen":
                    item["chemical"] = "hydrogen/gaseous-30bar"
    _edit(library / "processes" / "fixture-electrolysis" / "process.yaml", change)
    _edit(library / "processes" / "fixture-ammonia" / "process.yaml", change)
    # the hydrogen market follows its supplier's grade (a market of the substance has no supplier now)
    _edit(library / "markets" / "hydrogen.yaml", lambda data: data["markets"][0].update(product="hydrogen/gaseous-30bar"))


def test_catalog_aggregates_grades_by_slug(library: Path, tmp_path: Path) -> None:
    _grade_the_fixture_hydrogen(library)
    report = build_catalog.build(library, tmp_path / "out", None, commit="fixture")
    assert report.errors == []
    detail = _json(tmp_path / "out" / "processes" / "fixture-electrolysis.json")
    h2 = next(f for f in detail["chemistry"]["outputs"] if f["inventory_key"] == "product:H2")
    assert (h2["chemical"], h2["grade"]) == ("hydrogen", "gaseous-30bar")
    o2 = next(f for f in detail["chemistry"]["outputs"] if f["inventory_key"] == "product:O2")
    assert o2["grade"] is None
    summary = next(p for p in _json(tmp_path / "out" / "catalog.json")["processes"] if p["id"] == "fixture-electrolysis")
    assert "hydrogen" in summary["outputs"]
    graph = _json(tmp_path / "out" / "graph.json")
    ids = {n["id"] for n in graph["nodes"]}
    assert "chemical:hydrogen" in ids and not any("/" in i for i in ids)
    hydrogen = next(c for c in _json(tmp_path / "out" / "chemicals.json")["chemicals"] if c["slug"] == "hydrogen")
    grades = {g["slug"]: g for g in hydrogen["grades"]}
    assert grades["gaseous-30bar"]["produced_by"] == [{"process": "fixture-electrolysis", "role": "main-product"}]
    assert grades["gaseous-30bar"]["consumed_by"] == [{"process": "fixture-ammonia", "role": "reactant"}]
    assert grades["liquid"]["produced_by"] == [] and grades["liquid"]["consumed_by"] == []
    assert hydrogen["produced_by"] == [{"process": "fixture-electrolysis", "role": "main-product"}]


def test_unknown_grade_is_a_catalog_error(library: Path, tmp_path: Path) -> None:
    _edit(library / "processes" / "fixture-electrolysis" / "process.yaml", lambda d: d["chemistry"]["outputs"][0].update(chemical="hydrogen/slush"))
    report = build_catalog.build(library, tmp_path / "out", None, commit="fixture")
    assert any("unknown grade hydrogen/slush" in e for e in report.errors)


def test_lci_names_the_grade_as_reference_product(library: Path, tmp_path: Path) -> None:
    _grade_the_fixture_hydrogen(library)
    report = build_lci.build(library, tmp_path / "out", "0.1.0", commit="fixture")
    assert report.errors == []
    package = _json(tmp_path / "out" / "lci" / "datapackage.json")
    electrolysis = next(p for p in package["processes"] if p["id"] == "fixture-electrolysis")
    by_code = {a["code"].rsplit(":", 1)[1]: a for a in electrolysis["activities"]}
    assert by_code["H2"]["reference_product"] == "Hydrogen, gaseous, 30 bar"
    assert (by_code["H2"]["chemical"], by_code["H2"]["grade"]) == ("hydrogen", "gaseous-30bar")
    assert by_code["O2"]["reference_product"] == "Oxygen vented or sold"  # no grade: the title, as before


def _set_energy(library: Path, value: float) -> None:
    def change(data):
        for exchange in data["exchanges"]:
            if exchange["key"] == "product:H2":
                exchange["properties"] = {"energy": value, "source": "fixture"}
    _edit(library / "processes" / "fixture-electrolysis" / "lca" / "dataset.yaml", change)


def test_study_properties_are_checked_against_the_registry(library: Path, tmp_path: Path) -> None:
    _set_energy(library, 119960.0)  # kJ/kg, the registry's LHV
    report = build_lci.build(library, tmp_path / "a", "0.1.0", commit="fixture")
    assert report.warnings == []
    checks = next(p for p in _json(tmp_path / "a" / "lci" / "datapackage.json")["processes"] if p["id"] == "fixture-electrolysis")["datasets"][0]["property_checks"]
    assert [(c["key"], c["property"], c["status"]) for c in checks] == [("product:H2", "energy", "match")]

    _set_energy(library, 141790.0)  # an HHV given as the energy content
    report = build_lci.build(library, tmp_path / "b", "0.1.0", commit="fixture")
    assert any("energy 141790 kJ/kg differs from the registry's 119960 kJ/kg of hydrogen" in w for w in report.warnings)

    _edit(library / "lci" / "mappings.yaml", lambda d: d["exchanges"].update({"fixture-electrolysis/product:H2": {"properties_reason": "the study allocates by HHV on purpose"}}))
    report = build_lci.build(library, tmp_path / "c", "0.1.0", commit="fixture")
    assert report.warnings == []
    checks = next(p for p in _json(tmp_path / "c" / "lci" / "datapackage.json")["processes"] if p["id"] == "fixture-electrolysis")["datasets"][0]["property_checks"]
    assert checks[0]["status"] == "overridden" and checks[0]["reason"] == "the study allocates by HHV on purpose"


def test_property_without_a_registry_value_is_unchecked() -> None:
    products = reg.load(_yaml(REGISTRY))
    assert reg.compare_property(products, "argon", None, "energy", 10.0)["status"] == "unchecked"
    assert reg.compare_property(products, "argon", None, "energy", None) is None


def test_property_of_a_product_not_in_kg_is_unchecked(library: Path, tmp_path: Path) -> None:
    products = reg.load(_yaml(REGISTRY))
    result = reg.compare_property(products, "hydrogen", None, "energy", 10800.0, "m3")
    assert (result["status"], result["unit"], result["registry"]) == ("unchecked", "kJ/m3", None)

    def to_m3(data):  # about 10 800 kJ per m3 of hydrogen: no mismatch against 119 960 kJ/kg
        for exchange in data["exchanges"]:
            if exchange["key"] == "product:H2":
                exchange.update(unit="m3", amount=464.0, properties={"energy": 10800.0, "source": "fixture"})
        data["allocation"] = {"method": "shares", "shares": {"H2": 0.9, "O2": 0.1}, "source": "fixture"}  # mass cannot weigh m3
    _edit(library / "processes" / "fixture-electrolysis" / "lca" / "dataset.yaml", to_m3)
    _edit(library / "processes" / "fixture-electrolysis" / "lca" / "lca.yaml", lambda d: d.update(allocation={"method": "shares", "shares": {"H2": 0.9, "O2": 0.1}}))
    report = build_lci.build(library, tmp_path / "out", "0.1.0", commit="fixture")
    assert report.errors == [] and not any("differs from the registry" in w for w in report.warnings), (report.errors, report.warnings)
    checks = next(p for p in _json(tmp_path / "out" / "lci" / "datapackage.json")["processes"] if p["id"] == "fixture-electrolysis")["datasets"][0]["property_checks"]
    assert [(c["key"], c["status"], c["unit"]) for c in checks] == [("product:H2", "unchecked", "kJ/m3")]


def test_unused_flow_grades_are_a_catalog_warning(library: Path, tmp_path: Path) -> None:
    _edit(library / "chemicals" / "chemicals.yaml", lambda d: d.setdefault("flow_grades", {}).update({"fixture-electrolysis/product:H2-renamed": "hydrogen/gaseous-30bar"}))
    assert reg.unused_flow_grades(reg.load(_yaml(library / "chemicals" / "chemicals.yaml")), {"fixture-electrolysis/product:H2"}) == ["fixture-electrolysis/product:H2-renamed"]
    report = build_catalog.build(library, tmp_path / "out", None, commit="fixture")
    assert report.errors == []
    assert any("flow_grades.fixture-electrolysis/product:H2-renamed: no process has a flow" in w for w in report.warnings), report.warnings


# --- taxonomy --------------------------------------------------------------------------------


def test_taxonomy_matches_its_schema_and_the_process_schema_enum() -> None:
    taxonomy = _yaml(KIT / "taxonomy" / "families.yaml")
    assert list(_validator("families.schema.json").iter_errors(taxonomy)) == []
    slugs = [f["slug"] for f in taxonomy["families"]]
    assert len(slugs) == len(set(slugs))
    groups = {g["slug"] for g in taxonomy["groups"]}
    assert {f["group"] for f in taxonomy["families"]} <= groups
    enum = _json(KIT / "schemas" / "process.schema.json")["$defs"]["family"]["enum"]
    assert enum == sorted(slugs), "add the family to taxonomy/families.yaml and to process.schema.json $defs.family together"


def test_asu_families_validate_and_unknown_families_do_not() -> None:
    validator = _validator("process.schema.json")
    manifest = _yaml(ASU_MANIFEST)
    assert list(validator.iter_errors(manifest)) == []
    manifest["families"] = [*manifest["families"], "space-elevators"]
    assert any("space-elevators" in e.message for e in validator.iter_errors(manifest))


def test_catalog_families_carry_the_isic_classes(tmp_path: Path) -> None:
    build_catalog.build(LIBRARY, tmp_path / "out", None, commit="fixture")
    families = {f["slug"]: f for f in _json(tmp_path / "out" / "catalog.json")["families"]}
    assert families["ammonia"] == {"slug": "ammonia", "count": 1, "title": "Ammonia", "group": "fertilizers", "isic": ["2012"], "nace": ["20.15"]}
    assert families["hydrogen"]["isic"] == ["2011"]


# --- coverage --------------------------------------------------------------------------------


def test_coverage_roadmap_is_complete_and_consistent() -> None:
    data = _yaml(KIT / "coverage.yaml")
    assert list(_validator("coverage.schema.json").iter_errors(data)) == []
    entries = data["entries"]
    assert len(entries) >= 50
    # ADR 0073: ranks are unique and ascend in file order, but need not be contiguous, and an
    # entry without one is not ranked yet and follows every ranked entry, ordered by id
    ranks = [e["rank"] for e in entries if e.get("rank") is not None]
    assert ranks == sorted(set(ranks)), "ranks must be unique and ascend in file order"
    assert all(r >= 1 for r in ranks)
    unranked = [e["id"] for e in entries if e.get("rank") is None]
    assert [e["id"] for e in entries[len(ranks):]] == unranked, "unranked entries come last"
    assert unranked == sorted(unranked), "unranked entries are ordered by id"
    ids = {e["id"] for e in entries}
    assert len(ids) == len(entries)
    families = {f["slug"] for f in _yaml(KIT / "taxonomy" / "families.yaml")["families"]}
    for entry in entries:
        assert entry["family"] in families, entry["id"]
        assert set(entry.get("feeds", [])) <= ids, entry["id"]
        cited = [entry["volume"].get("source"), *entry.get("open_sources", [])]
        assert {s for s in cited if s} <= set(data["sources"]), entry["id"]
    assert sum(1 for e in entries if e.get("next")) == 10


def test_coverage_json_counts_the_covered_top_entries(library: Path, tmp_path: Path) -> None:
    shutil.copy(KIT / "coverage.yaml", library / "coverage.yaml")
    _edit(library / "coverage.yaml", lambda d: next(e for e in d["entries"] if e["id"] == "hydrogen").update(covered_by=[{"process": "fixture-electrolysis", "tier": 2}]))
    report = build_catalog.build(library, tmp_path / "out", None, commit="fixture")
    coverage = _json(tmp_path / "out" / "coverage.json")
    # asu-1 is not in the fixture library: its entry counts as uncovered here
    assert coverage["summary"] == {"basis": build_catalog.SUMMARY_BASIS, "top": 50, "covered": 1, "by_tier": {"2": 1}}
    assert any("covered_by unknown process 'asu-1'" in e for e in report.errors)
    assert [e["id"] for e in coverage["entries"]][:3] == ["ammonia", "hydrogen", "air-separation"]


def test_library_without_coverage_writes_none(tmp_path: Path) -> None:
    build_catalog.build(LIBRARY, tmp_path / "out", None, commit="fixture")
    assert not (tmp_path / "out" / "coverage.json").exists()


def test_the_library_coverage_counts_asu_1(tmp_path: Path) -> None:
    report = build_catalog.build(KIT, tmp_path / "out", None, commit="fixture")
    assert report.errors == []
    coverage = _json(tmp_path / "out" / "coverage.json")
    assert coverage["summary"]["covered"] >= 1
    air = next(e for e in coverage["entries"] if e["id"] == "air-separation")
    assert air["covered_by"][0]["process"] == "asu-1"


def test_docs_table_is_what_the_generator_writes() -> None:
    """docs/coverage.md's table is written by scripts/coverage_report.py (ADR 0073), so the doc
    cannot drift from coverage.yaml and a branch that adds an entry regenerates it instead of
    merging it."""
    import importlib.util

    spec = importlib.util.spec_from_file_location("coverage_report", KIT / "scripts" / "coverage_report.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    doc = (KIT / "docs" / "coverage.md").read_text(encoding="utf-8")
    entries = _yaml(KIT / "coverage.yaml")["entries"]
    assert doc == module.rewrite(doc, entries), "run python scripts/coverage_report.py"


def test_the_generated_table_keeps_the_rank_and_the_other_burdens() -> None:
    """The columns the generator writes, on an entry of each kind."""
    import importlib.util

    spec = importlib.util.spec_from_file_location("coverage_report", KIT / "scripts" / "coverage_report.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    ranked = {"rank": 7, "id": "x", "title": "X", "family": "f", "tier": 2,
              "volume": {"band": "n/a"}, "relevance": {"ghg": "high", "other": ["N2O", "NOx"]},
              "covered_by": [{"process": "x-1", "tier": 2}]}
    assert module.row(ranked) == "| 7 | `x` | X | f | n/a, to be sourced | high; N2O, NOx | - | - | 2 | x-1 (T2) |"
    unranked = {**ranked, "covered_by": []}
    del unranked["rank"]
    assert module.row(unranked).startswith("| - | `x` |")
    assert module.row(unranked).endswith("| 2 | - |")
    # the unranked entries follow the ranked ones, ordered by id
    order = module.order([{"id": "b"}, {"rank": 2, "id": "r2"}, {"id": "a"}, {"rank": 1, "id": "r1"}])
    assert [e["id"] for e in order] == ["r1", "r2", "a", "b"]


def _readme_counts_module():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "readme_counts", KIT / "scripts" / "readme_counts.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_readme_counts_are_what_the_generator_writes() -> None:
    """README.md's counts are written by scripts/readme_counts.py, so the front page cannot
    drift from the library. It said "50 processes" until 2026-12-28, by which time there were
    338: hand-written figures that nothing generated and no test checked."""
    module = _readme_counts_module()
    readme = (KIT / "README.md").read_text(encoding="utf-8")
    counts = module.counts(KIT / "processes")
    assert readme == module.rewrite(readme, counts), "run python scripts/readme_counts.py"


def test_readme_says_the_atlas_shows_every_process() -> None:
    """The Process Atlas sentence is prose, outside the generated block, and it claims every
    process is public. That is true while every manifest says so, and the claim has to be
    corrected by hand on the day one does not."""
    module = _readme_counts_module()
    readme = (KIT / "README.md").read_text(encoding="utf-8")
    counts = module.counts(KIT / "processes")
    assert "which is all of them," in readme, (
        "README.md: the Atlas sentence has been reworded; it has to keep saying which processes "
        "the Atlas shows (it is prose, not generated)")
    assert counts["public"] == counts["processes"], (
        f"README.md says the Atlas shows all of them, but {counts['processes'] - counts['public']} "
        "process(es) are not public with a licence; correct the sentence by hand")


def test_the_counts_read_manifests_and_not_folders(tmp_path: Path) -> None:
    """A folder with no process.yaml is a brief in a process slot, not a process: counting
    folders overstated the library by three on 2026-12-28."""
    module = _readme_counts_module()
    processes = tmp_path / "processes"
    (processes / "real-1").mkdir(parents=True)
    (processes / "real-1" / "process.yaml").write_text(
        "maturity: concept\npublication: {status: public, license: CC-BY-4.0}\n")
    (processes / "brief-1").mkdir()  # a README and a DESIGN.md, no manifest
    (processes / "brief-1" / "README.md").write_text("# brief\n")
    counts = module.counts(processes)
    assert counts["processes"] == 1
    assert counts["public"] == 1
    assert counts["maturity"] == {"concept": 1}
    assert counts["runs"] == 0 and counts["processes_with_runs"] == 0


def test_the_counts_sum_the_runs_and_report_the_uncosted_ones(tmp_path: Path) -> None:
    """The cost is summed from the runs, and a run without one is counted, not assumed zero."""
    module = _readme_counts_module()
    processes = tmp_path / "processes"
    for name, runs in (("a-1", [12.5, 7.5]), ("b-1", [None])):
        (processes / name).mkdir(parents=True)
        (processes / name / "process.yaml").write_text("maturity: screening\n")
        for i, spend in enumerate(runs):
            d = processes / name / "runs" / f"{i}"
            d.mkdir(parents=True)
            d.joinpath("run.yaml").write_text(
                "cost_usd: {}\n".format(spend) if spend is not None else "started: today\n")
    counts = module.counts(processes)
    assert counts["runs"] == 3 and counts["processes_with_runs"] == 2
    assert counts["cost_usd"] == 20 and counts["uncosted"] == 1
    assert counts["public"] == 0  # no publication block: not public


def _prose(block: str) -> str:
    """The wrapped block as one line again: the generator reflows to 100 columns, so a phrase
    straddles a line break and cannot be looked for in the block itself."""
    return " ".join(block.split("\n")[1:-1])  # without the two markers


BASE = {"processes": 338, "runs": 206, "processes_with_runs": 44, "cost_usd": 755,
        "uncosted": 2, "maturity": {"concept": 337, "screening": 1}, "public": 338}


def test_the_paragraph_states_round_figures_and_wraps() -> None:
    """The figures are floored, so adding a process does not rewrite the front page."""
    module = _readme_counts_module()
    text = module.paragraph(BASE)
    prose = _prose(text)
    assert "More than 300 processes and more than 200 recorded agent runs" in prose
    assert "in more than 40 of them, for over US$500" in prose
    assert "338" not in prose and "206" not in prose and "755" not in prose
    assert max(len(line) for line in text.split("\n")) <= module.WIDTH
    assert text.startswith(module.START) and text.endswith(module.END)


def test_the_figures_do_not_move_until_a_step_is_crossed() -> None:
    """The point of flooring: a hundred pull requests a day must not each rewrite this line, or
    every one of them conflicts with the others on it."""
    module = _readme_counts_module()
    same = module.paragraph({**BASE, "processes": 399, "runs": 299, "cost_usd": 999,
                             "processes_with_runs": 49})
    assert same == module.paragraph(BASE)
    moved = module.paragraph({**BASE, "processes": 400})
    assert "More than 400 processes" in _prose(moved)


def test_the_maturity_phrase_carries_no_count_that_moves() -> None:
    """Flooring these would print "300 at concept stage and 1 at screening", which reads as
    though 38 processes had no maturity at all."""
    module = _readme_counts_module()
    assert "all but one at concept stage, which is at screening" in _prose(module.paragraph(BASE))
    every = module.paragraph({**BASE, "maturity": {"concept": 338}})
    assert "all at concept stage, none independently reviewed" in _prose(every)
    several = module.paragraph({**BASE, "maturity": {"concept": 330, "screening": 5, "basic": 3}})
    # the remainder is listed commonest first, as the levels themselves are
    assert "all but eight at concept stage, the rest at screening, basic" in _prose(several)
    assert "none with a stated maturity" in _prose(module.paragraph({**BASE, "maturity": {}}))


def test_the_generator_refuses_a_readme_without_its_markers() -> None:
    """Without the markers the paragraph cannot be found, and silently appending it would be
    worse than stopping."""
    module = _readme_counts_module()
    with pytest.raises(SystemExit, match="markers are missing"):
        module.rewrite("# A README with no markers\n", {"processes": 1, "runs": 0,
                                                        "processes_with_runs": 0, "cost_usd": 0,
                                                        "uncosted": 0, "maturity": {}, "public": 0})
