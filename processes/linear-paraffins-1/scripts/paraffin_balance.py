"""Steady state in kg/h and kW. Basis and assumptions in DESIGN.md."""
import json
import os
from pathlib import Path

mw = dict(NC12=170.34, DEC=138.254, TET=132.206, BT=134.196, HEP=100.205, TOL=92.141)
z = dict(NC12=.327166, DEC=.375949, TET=.294592, BT=.00229228)
mass = sum(z[i]*mw[i] for i in z)
feed = {i: 30000*x*mw[i]/mass for i,x in z.items()}
volume = 30000/820*1734/1158
solvent = dict(HEP=volume*.8*685, TOL=volume*.2*865)
loss = .0001
extract = dict(NC12=feed['NC12']*.982)
impurity = extract['NC12']*(1/.996-1)
for i in ('DEC','TET'):
    extract[i] = impurity*feed[i]/(feed['DEC']+feed['TET'])
raff = {i:x-extract.get(i,0) for i,x in feed.items()}
streams = {}
duties = {}


def scale(s,k):
    return {i:x*k for i,x in s.items()}


def stream(tag,s,t,p):
    mol = {i:x/mw[i] for i,x in s.items()}
    streams[tag] = dict(flow=sum(s.values()), composition=scale(mol,1/sum(mol.values())),
                        temperature=t+273.15, pressure=p)


makeup = scale(solvent,loss)
stream('S1',feed,45,500)
stream('S2',makeup,40,150)
stream('S3',solvent,40,150)
# Pump work and feed heating, taking shaft work into the liquid.
power = (30000/820*2000+volume*2350)/.7/3600
heat = (30000*190+sum(solvent.values())*195)*2.2/3600
duties.update(W=power, H=heat-power)
outputs = []
for k,cut,f in [('E',extract,.35),('R',raff,.65)]:
    light = scale(solvent,f)
    top = scale(light,1-loss)
    bottom = cut | scale(light,loss)
    outputs.append(bottom)
    stream(k+'1',cut | light,235,2500)
    stream(k+'2',top,40,150)
    stream(k+'3',bottom,40,150)
    # Binary saturated-liquid pinch at constant relative volatility.
    nl = sum(x/mw[i] for i,x in light.items())
    nh = sum(x/mw[i] for i,x in cut.items())
    x = nl/(nl+nh)
    y = 4*x/(1+3*x)
    minimum = (1-y)/(y-x)
    assert 2 > minimum
    boil = 3*sum(top.values())*330/3600
    duties[k+'H'] = boil
    duties[k+'C'] = boil+sum((cut | light).values())*195*2.2/3600
    print(k, 'Rmin',minimum,'bottom',sum(bottom.values()))
for i,v in (feed | makeup).items():
    assert abs(sum(s.get(i,0) for s in outputs)-v)<1e-8
assert extract['NC12']/sum(outputs[0].values()) >= .98
print(duties,makeup)
if os.getenv('BALANCE_OUTPUT'):
    values = {i:dict(duty=q) for i,q in duties.items()}
    Path(os.environ['BALANCE_OUTPUT']).write_text(json.dumps({
        'contract':'balance-output/1','script':'scripts/paraffin_balance.py',
        'cases':{'design':streams | values}}))
