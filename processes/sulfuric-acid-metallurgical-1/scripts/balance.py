"""Steady net streams in kg/h and duties in kW. ASSUMED splits per DESIGN.md."""
import json
import math
import os
from pathlib import Path

MW = dict(N2=28.014, O2=31.998, SO2=64.058, SO3=80.057, H2O=18.015,
          H2SO4=98.072, SiO2=60.083)


def balance():
    acid = 1e6 / 24
    first = .95 * .999
    second = (.95 * .001 + .05 * .96) * .998
    sulfur = acid / MW["H2SO4"] / (first + second)
    dry = sulfur / .04
    wet = dry * .03 * MW["H2O"]
    makeup = acid * (MW["H2O"] / MW["H2SO4"] + .02 / .98)

    def gas(converted=0, absorbed=0):
        mol = dict(N2=.87 * dry, O2=.09 * dry - converted * sulfur / 2,
                   SO2=sulfur * (1 - converted), SO3=sulfur * (converted - absorbed))
        return {k: v * MW[k] for k, v in mol.items() if v}

    def solution(fraction):
        return dict(H2SO4=acid * fraction, H2O=acid * fraction * .02 / .98)

    split = first / (first + second)
    streams = dict(
        RAW=dict(gas(), H2O=wet * 2 / 3, H2SO4=100, SiO2=50),
        WASH=dict(H2O=wet / 3 + 950),
        SCRUBBED=dict(gas(), H2O=wet + 90, H2SO4=10),
        CAKE=dict(SiO2=50, H2O=50),
        BLEED=dict(H2SO4=90, H2O=810),
        MIST=dict(H2SO4=10, H2O=90),
        WEAK=dict(H2SO4=100, H2O=900),
        CLEAN=dict(gas(), H2O=wet), DRY=gas(), COMP=gas(), HOT=gas(),
        MOIST=dict(H2O=wet), MAKEUP=dict(H2O=makeup - wet),
        WATER1=dict(H2O=makeup * split), WATER2=dict(H2O=makeup * (1 - split)),
        PASS3=gas(.95), INTER=gas(.95, first), REHEAT=gas(.95, first),
        PASS4=gas(.998, first), TAIL=gas(.998, first + second),
        ACID1=solution(split), ACID2=solution(1 - split), PRODUCT=solution(1))
    result = {}
    for key, masses in streams.items():
        total = sum(masses.values())
        assert min(masses.values()) >= 0
        result[key] = dict(flow=total, composition={k: v / total for k, v in masses.items()})
    blower = dry * 8.314 * 323 * math.log(130 / 98) / .70 / 3600
    inter = dry - sulfur * (.95 / 2 + first)
    for key, duty in dict(DRIVE=blower, AUX=.1 * blower, TRIM1=dry * 30 * 15 / 3600,
                          TRIM2=inter * 30 * 5 / 3600).items():
        result[key] = dict(duty=duty)
    return result


if __name__ == "__main__":
    values = balance()
    for name, state in values.items():
        print(name, state.get("flow", state.get("duty")))
    if target := os.getenv("BALANCE_OUTPUT"):
        Path(target).write_text(json.dumps({"contract": "balance-output/1",
            "script": "scripts/balance.py", "cases": {"design": values}}))
