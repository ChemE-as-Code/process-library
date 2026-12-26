"""Steady-state apparent component balance, kg/h and kW. ASSUMED splits in DESIGN.md."""
import json
import os
from pathlib import Path

# Atom counts ordered C, H, O. MF represents the net dimer side reaction.
atoms = dict(FA=(1, 2, 1), TX=(3, 6, 3), MF=(2, 4, 2), W=(0, 2, 1), BZ=(6, 6, 0))
weights = (12.011, 1.008, 15.999)


def totals(parts):
    result = [sum(parts.values()), 0., 0., 0.]
    for key, mass in parts.items():
        mw = sum(a*b for a, b in zip(atoms[key], weights))
        for i, count in enumerate(atoms[key]):
            result[i+1] += mass * count / mw
    return result


def balance():
    product, side, loss = 1000, 10, 10
    fresh = product + side + loss
    weak, water, solvent = 3000, 2100, 4200
    streams = {
        'S1': dict(FA=fresh, W=fresh),
        'S2': dict(FA=fresh+weak, W=water),
        'S3': dict(W=fresh),
        'S4': dict(FA=weak+loss, W=water, TX=product, MF=side),
        'S5': dict(FA=weak, W=water),
        'S6': dict(BZ=solvent, TX=product, MF=side, FA=loss),
        'S7': dict(BZ=solvent),
        'S8': dict(TX=product, MF=side, FA=loss),
        'S9': dict(TX=product),
        'S10': dict(MF=side, FA=loss),
        'S11': dict(W=fresh),
    }
    for inputs, outputs in [('1 5','2 3'), ('2','4'), ('4 7','5 6'),
                            ('6','7 8'), ('8','9 10'), ('3','11'), ('1','9 10 11')]:
        def total(ids):
            return [sum(col) for col in zip(*(totals(streams['S'+i]) for i in ids.split()))]
        assert max(abs(a-b) for a,b in zip(total(inputs),total(outputs))) < 1e-6

    results = {key: dict(flow=sum(parts.values()),
                         composition={c: m/sum(parts.values()) for c,m in parts.items()})
               for key,parts in streams.items() if key != 'S11'}
    # kJ/h at 1 t/h product. ASSUMED cp and vaporisation bases in D-003.
    def mass(key):
        return sum(streams[key].values())

    overhead = streams['S4']
    sensible = [
        3 * (mass('S1') * (365-323) + mass('S5') * (365-313)),
        3 * mass('S2') * (373-365),
        2 * (mass('S6') * (353-313) + mass('S8') * (370-353)),
        2 * mass('S8') * (388-370),
    ]
    latent = [
        mass('S3') * 2280,
        overhead['W'] * 2260 + overhead['FA'] * 1800
        + (overhead['TX'] + overhead['MF']) * 400,
        1.3 * solvent * 395,
        2 * product * 400,
    ]
    for i, (heating, boilup) in enumerate(zip(sensible, latent), 1):
        load = heating + boilup
        results[f'Q{i}'] = dict(duty=load/3600)
    return results


if __name__ == '__main__':
    data = balance()
    print('Steam kg/t at 2100 kJ/kg', sum(d.get('duty',0) for d in data.values())*3600/2100)
    if path := os.getenv('BALANCE_OUTPUT'):
        Path(path).write_text(json.dumps(dict(contract='balance-output/1',
            script='scripts/balance.py', cases=dict(design=data))))
