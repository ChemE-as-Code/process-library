"""Write the Aspen Plus inputs of the property study (DESIGN.md D-014) from the plant's model
`../ethyl-acetate-1.inp`: the same flowsheet, specs and feeds, with the NRTL binary parameters of
one set of nrtl_sets.py in its PROP-DATA paragraph (nothing else changes).

  (the plant's own model, ../ethyl-acetate-1.inp, is the first set: the retrieved ETOH/EAC and
  ETOH/H2O pairs; ester/water, and every acid pair, ideal)
  ea-set-aspen.inp   plus the databank pair for ester/water (LLE-ASPEN)
  ea-set-dwsim.inp   DWSIM's three pairs (acid pairs ideal)
  ea-set-lai.inp     Lai et al.'s three pairs (acid pairs ideal)

Run: python make_inputs.py  (writes next to this file)
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from nrtl_sets import SETS  # noqa: E402

PLANT = (HERE.parent / "ethyl-acetate-1.inp").read_text(encoding="ascii")
TLO, THI = "273.15", "473.15"


def rows(setname):
    out = []
    for (p, q), (aij, bij, aji, bji, c) in SETS[setname].items():
        out.append(f"    BPVAL {p} {q} {aij:.10g} {bij:.10g} {c:.10g} 0. 0. 0. {TLO} {THI}")
        out.append(f"    BPVAL {q} {p} {aji:.10g} {bji:.10g} {c:.10g} 0. 0. 0. {TLO} {THI}")
    return "\n".join(out)


def with_sets(text, header, body):
    text = text.replace("PARAM NSTAGE=10", "PARAM NSTAGE=10 ALGORITHM=NEWTON MAXOL=100")  # C-103: the Lai set needs it (see README)
    block = re.search(r"; NRTL binary parameters.*?(?=^FLOWSHEET)", text, re.S | re.M).group(0)
    new = f"; {header}\nPROP-DATA NRTL-1\n    IN-UNITS SI\n    PROP-LIST NRTL\n{body}\n"
    return text.replace(block, new)


def main():
    # the plant's two retrieved pairs, then the databank ester/water pair (LLE-ASPEN)
    keep = [l for l in re.search(r"PROP-DATA NRTL-1.*?(?=^FLOWSHEET)", PLANT, re.S | re.M).group(0).splitlines() if l.strip().startswith("BPVAL")]
    lle = [
        f"    BPVAL EAC H2O {SETS['Aspen'][('EAC', 'H2O')][0]} {SETS['Aspen'][('EAC', 'H2O')][1]} 0.2 0. 0. 0. 273.15 343.55",
        f"    BPVAL H2O EAC {SETS['Aspen'][('EAC', 'H2O')][2]} {SETS['Aspen'][('EAC', 'H2O')][3]} 0.2 0. 0. 0. 273.15 343.55",
    ]
    text = with_sets(
        PLANT.replace("TITLE 'ethyl-acetate-1 case design'", "TITLE 'ethyl-acetate-1 property study: Aspen databank set'"),
        "NRTL binary parameters as retrieved from APV140 VLE-IG (ETOH/EAC, ETOH/H2O) and APV140 LLE-ASPEN (EAC/H2O), PROPERTY-REP PARAMS",
        "\n".join(keep + lle),
    )
    (HERE / "ea-set-aspen.inp").write_text(text, encoding="ascii", newline="\r\n")
    for name, key, header in (
        ("dwsim", "DWSIM", "NRTL binary parameters of DWSIM 9.0.5's own package for ETOH/EAC, ETOH/H2O, EAC/H2O (A in cal/mol, b = A/R, R = 1.98721), nrtl_sets.py"),
        ("lai", "Lai", "NRTL binary parameters of Lai et al. 2007, Chem. Eng. Sci. 62, 878 (doi 10.1016/j.ces.2006.10.019), Table 1, pairs ETOH/EAC, ETOH/H2O, EAC/H2O only"),
    ):
        text = with_sets(
            PLANT.replace("TITLE 'ethyl-acetate-1 case design'", f"TITLE 'ethyl-acetate-1 property study: {name} set'"),
            header,
            rows(key),
        )
        (HERE / f"ea-set-{name}.inp").write_text(text, encoding="ascii", newline="\r\n")



# ---- the enthalpy probe (E-101 and the heat of reaction, DESIGN.md D-014): FLASH2 of each pure
# liquid and of the reactor feed and product compositions, one block per state; the enthalpies are
# read from the report. Same property set as ea-set-aspen.inp (Aspen's databank pairs).
STATES = []
for T in (298.15, 305.2, 363.15):
    for c in ("ETOH", "HAC", "EAC", "H2O"):
        STATES.append((f"{c}_{int(T)}", T, 380000.0, {c: 1.0}))
FEED = {"HAC": 0.473972, "ETOH": 0.475062, "EAC": 0.0422, "H2O": 0.008766}
PROD = {"HAC": 0.000236989, "ETOH": 0.00132698, "EAC": 0.515933, "H2O": 0.482503}
for T in (298.15, 305.2, 363.15):
    STATES.append((f"FEED_{int(T)}", T, 380000.0, FEED))
    STATES.append((f"PROD_{int(T)}", T, 380000.0, PROD))
# the pure acid as liquid and as vapour at its boiling point: the heat of vaporisation Aspen uses
STATES.append(("HAC_VAP", 391.05, 101325.0, {"HAC": 1.0}))


def enthalpy_probe():
    text = (HERE / "ea-set-aspen.inp").read_text(encoding="ascii")
    head = text[: text.index("FLOWSHEET")].replace("property study: Aspen databank set", "enthalpy probe")
    flow, streams, blocks = ["FLOWSHEET"], [], []
    labels = []
    for k, (name, T, P, x) in enumerate(STATES):
        n = f"{k:02d}"
        labels.append(f"{n}={name}")
        flow.append(f"    BLOCK B{n} IN=F{n} OUT=V{n} L{n}")
        fr = " / ".join(f"{k} {v:.9g}" for k, v in x.items())
        streams.append(f"STREAM F{n}\n    SUBSTREAM MIXED TEMP={T} PRES={P:.0f}. MOLE-FLOW=1.0\n    MOLE-FRAC {fr}")
        if name == "HAC_VAP":
            blocks.append(f"BLOCK B{n} FLASH2\n    PARAM VFRAC=0.5 PRES={P:.0f}.")
        else:
            blocks.append(f"BLOCK B{n} FLASH2\n    PARAM TEMP={T} PRES={P:.0f}.")
    out = head + "; blocks B<nn>, feeds F<nn>, outlets V<nn> (vapour) and L<nn> (liquid): " + " ".join(labels) + "\n" + "\n".join(flow) + "\n" + "\n".join(streams) + "\n" + "\n".join(blocks) + "\n"
    (HERE / "enthalpy-probe.inp").write_text(out, encoding="ascii", newline="\r\n")


# ---- the liquid-liquid probe: FLASH3 (vapour, two liquids) of the stripper feed S8 at the decanter's
# 313.15 K and of ester/water 1:1 at 298.15 K, per property set; 101.325 kPa
def lle_probe(name):
    text = (HERE / f"ea-set-{name}.inp").read_text(encoding="ascii")
    head = text[: text.index("FLOWSHEET")].replace(f"property study: {name} set", f"liquid-liquid probe: {name} set")
    s8 = "ETOH 0.00387 / EAC 0.019835 / H2O 0.976295"
    out = head + (
        "FLOWSHEET\n    BLOCK B1 IN=F1 OUT=V1 L1 M1\n    BLOCK B2 IN=F2 OUT=V2 L2 M2\n"
        f"STREAM F1\n    SUBSTREAM MIXED TEMP=313.15 PRES=101325. MOLE-FLOW=1.0\n    MOLE-FRAC {s8}\n"
        "STREAM F2\n    SUBSTREAM MIXED TEMP=298.15 PRES=101325. MOLE-FLOW=1.0\n    MOLE-FRAC EAC 0.5 / H2O 0.5\n"
        "BLOCK B1 FLASH3\n    PARAM TEMP=313.15 PRES=101325.\n"
        "BLOCK B2 FLASH3\n    PARAM TEMP=298.15 PRES=101325.\n"
    )
    (HERE / f"lle-probe-{name}.inp").write_text(out, encoding="ascii", newline="\r\n")


if __name__ == "__main__":
    enthalpy_probe()
    for n in ("aspen", "dwsim", "lai"):
        lle_probe(n)
