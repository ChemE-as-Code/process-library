"""CS2 concept, kmol/h and kJ/mol. ASSUMED inputs and Hess cycle in DESIGN.md."""
import json
import os
from math import isclose
from pathlib import Path

# Integer atom counts in C, H, S order. S8 equivalents include hot vapour.
atoms = dict(CH4=(1, 4, 0), S8=(0, 0, 8), CS2=(1, 0, 2), H2S=(0, 2, 1))
mw = {k: sum(a*b for a, b in zip(v, (12.011, 1.008, 32.065))) for k, v in atoms.items()}
streams = {}


def material(tag, temp, pressure, **rates):
    mass = {k: n*mw[k] for k, n in rates.items()}
    flow = sum(mass.values())
    streams[tag] = dict(temperature=temp, pressure=pressure, flow=flow,
                        composition={k: m/flow for k, m in mass.items()})


def totals(tags):
    result = [0.] * 4
    for tag in tags.split():
        state = streams[tag]
        result[0] += state['flow']
        for k, x in state['composition'].items():
            for i, count in enumerate(atoms[k], 1):
                result[i] += count*x*state['flow']/mw[k]
    return result


def check(inputs, outputs):
    for a, b in zip(totals(inputs), totals(outputs)):
        assert isclose(a, b, abs_tol=1e-8), (inputs, outputs, a, b)


feed = 100
extent = feed * .99
fresh = extent / 2
circulation = feed * 1.1 / 2
tear = circulation - fresh
gas = dict(CH4=feed-extent, CS2=extent, H2S=2*extent)
material('S1', 298.15, 400, CH4=feed)
material('S2', 413.15, 400, S8=fresh)
material('S3', 873.15, 300, S8=tear, **gas)
material('S4', 413.15, 400, S8=tear)
material('S5', 413.15, 270, **gas)
material('S6', 303.15, 150, CS2=extent*.999)
material('S7', 308.15, 140, CH4=feed-extent, H2S=2*extent, CS2=extent*.001)
check('S1 S2 S4', 'S3')
check('S3', 'S4 S5')
check('S5', 'S6 S7')
check('S1 S2', 'S6 S7')
assert isclose(circulation, fresh + streams['S4']['flow']/mw['S8'])

# Standard gas reaction and feed conditioning, then sensible heat of products.
s2 = 128.6
reaction = 116.9 + 2*(-20.6) + 74.9 - 2*s2
hot_cp = extent*(.05 + 2*.039) + (feed-extent)*.05
fire = (4*circulation*(s2-8) + extent*reaction
        + (hot_cp + 4*tear*.035)*575)/3.6
condenser = (4*tear*(s2-8+.035*575) + hot_cp*460)/3.6
product = streams['S6']['flow']
steam = product*.8/3.6
power = product*.05
cooling = steam + power + (hot_cp*105 + extent*.999*27)/3.6
for i, duty in enumerate((fire, condenser, steam, power, cooling), 1):
    streams[f'Q{i}'] = dict(duty=duty)
print('Product kg/h', product, 'reaction kJ/mol', reaction)
for tag, state in streams.items():
    print(tag, state.get('flow', state.get('duty'))/product)
if path := os.environ.get('BALANCE_OUTPUT'):
    Path(path).write_text(json.dumps({'contract': 'balance-output/1',
                                     'script': 'scripts/balance.py',
                                     'cases': {'design': streams}}))
