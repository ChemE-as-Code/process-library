"""Net shaft/reformer and arc shop, kg/h and kW. Basis in DESIGN.md."""
import json
import os
from pathlib import Path

MW = dict(FE=55.845, FEO=71.844, FE2O3=159.687, C=12.011, CH4=16.043,
          O2=31.998, N2=28.014, CO2=44.009, H2O=18.015, SIO2=60.083)


def balance():
    dri = 250000
    metal = dict(FE=.88*dri, FEO=.07*dri, C=.02*dri, SIO2=.03*dri)
    iron = metal['FE']/MW['FE'] + metal['FEO']/MW['FEO']
    gas = dri * 9.5 / 50 / MW['CH4']
    carbon = gas - metal['C']/MW['C']
    oxygen = (2*carbon + 2*gas + metal['FEO']/MW['FEO'] - 1.5*iron)/2
    nitrogen = oxygen*79/21
    scrap = dri/4
    steel = (iron*MW['FE'] + scrap*.939)*.97/.998
    # Iron lost to slag fixes how much incoming FeO escapes reduction.
    oxide = iron + scrap*.939/MW['FE'] - steel*.998/MW['FE']
    electrode = steel*.0025
    coal = steel*.009
    exhaust = (metal['C'] + scrap*.0046 + electrode + coal - steel*.002)/MW['C']
    lance = (oxide - metal['FEO']/MW['FEO'] + exhaust)/2
    streams = {}

    def add(key, **mass):
        flow = sum(mass.values())
        assert min(mass.values()) >= 0
        streams[key] = dict(flow=flow, composition={k: v/flow for k, v in mass.items()})

    add('PEL', FE2O3=iron/2*MW['FE2O3'], SIO2=metal['SIO2'])
    add('NG', CH4=gas*MW['CH4'])
    add('AIR', O2=oxygen*MW['O2'], N2=nitrogen*MW['N2'])
    add('DRI', **metal)
    add('FLUE', CO2=carbon*MW['CO2'], H2O=2*gas*MW['H2O'], N2=nitrogen*MW['N2'])
    add('SCRAP', FE=scrap*.939, C=scrap*.0046, SIO2=scrap*.0564)
    add('ELD', C=electrode)
    add('COAL', C=coal)
    add('LIME', CAO=steel*.059)
    add('OXY', O2=lance*MW['O2'])
    add('HOOD', O2=exhaust/2*MW['O2'], N2=exhaust/2*79/21*MW['N2'])
    add('STEEL', FE=steel*.998, C=steel*.002)
    add('SLAG', FEO=oxide*MW['FEO'], CAO=steel*.059,
        SIO2=metal['SIO2'] + scrap*.0564)
    add('STACK', N2=exhaust/2*79/21*MW['N2'], CO2=exhaust*MW['CO2'])
    streams['POWER'] = dict(duty=steel*.6)
    streams['AUX'] = dict(duty=dri*.11)
    return streams


if __name__ == '__main__':
    data = balance()
    for key, state in data.items():
        print(key, state.get('flow', state.get('duty')))
    if path := os.getenv('BALANCE_OUTPUT'):
        Path(path).write_text(json.dumps({'contract': 'balance-output/1',
                                         'script': 'scripts/balance.py',
                                         'cases': {'design': {f'S{i}': v for i, v in enumerate(data.values(), 1)}}}))
