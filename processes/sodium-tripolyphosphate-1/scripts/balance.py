"""Specified solids conversions and fired heat budget, ASSUMED per DESIGN.md."""
import json
import os
from pathlib import Path


def balance():
    streams = {}

    def add(key, temp, **mass):
        total = sum(mass.values())
        streams[key] = dict(flow=total, temperature=temp, pressure=101.325,
                            composition={k: v / total for k, v in mass.items()})

    # 10 kmol/h formula batches. 3% stop after one dehydration.
    acid = 30 * 97.994
    base = 50 * 39.997
    water = acid / 3 + base + 50 * 18.015
    add('A', 298, H3PO4=acid, H2O=acid/3)
    add('B', 298, NaOH=base, H2O=base)
    salts = dict(MSP=10*119.976, DSP=20*141.958)
    add('L', 363, **salts, H2O=water)
    add('D', 423, **salts)
    powder = dict(STPP=9.7*367.864, MSP=.3*119.976, PYRO=.3*265.901)
    bound = 19.7 * 18.015
    # MJ/h. Net enthalpy allowances relative to ambient liquid water.
    dryer = water*2.7 + sum(salts.values())*.125
    kiln = bound*2.7 + 19.7*50 + sum(salts.values())*.3
    fuel = (dryer+kiln)/(.65*50)
    gas = fuel/16.043
    add('F', 298, CH4=fuel)
    add('AIRIN', 298, N2=gas*22*28.014, O2=gas*5.85*31.998)
    # AP-42 Table 1.4-1 proxy, 42.15 g NOx as NO2/GJ HHV.
    no2_mass = fuel * 55.49 / 1000 * 42.15 / 1000
    no2 = no2_mass / 46.005  # kmol/h, N2 + 2 O2 -> 2 NO2
    exhaust = dict(N2=(gas*22-no2/2)*28.014, O2=(gas*3.85-no2)*31.998,
                   CO2=gas*44.009, H2O=gas*2*18.015, NO2=no2_mass)
    add('G', 1073, **exhaust)
    for key, t, fraction in [('GD', 1073, dryer/(dryer+kiln)), ('GK', 1073, kiln/(dryer+kiln)),
                              ('VD', 423, dryer/(dryer+kiln)), ('VK', 523, kiln/(dryer+kiln)),
                              ('VENT', 450, 1)]:
        m = {k: v*fraction for k, v in exhaust.items()}
        m['H2O'] += dict(VD=water, VK=bound, VENT=water+bound).get(key, 0)
        if key in ('VK', 'VENT'):
            m['STPP'] = 36 if key == 'VK' else .18
        add(key, t, **m)
    add('R', 400, STPP=35.82)
    powder['STPP'] -= 36
    add('K', 723, **powder)
    powder['STPP'] += 35.82
    add('C', 323, **powder)
    add('P', 323, **powder)
    streams['E'] = dict(duty=sum(powder.values())*.135)
    return streams


if __name__ == '__main__':
    data = dict(contract='balance-output/1', script='scripts/balance.py', cases=dict(design=balance()))
    if 'BALANCE_OUTPUT' in os.environ:
        Path(os.environ['BALANCE_OUTPUT']).write_text(json.dumps(data))
    else:
        print(json.dumps(data, indent=2))
