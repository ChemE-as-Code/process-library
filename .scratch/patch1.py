import os
R=os.environ['R']
p=R+'/.scratch/gen.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("""'in:i out:o',"reactor: conversion\\nreactions: [INV]",'R-301')""","""'in:i out:o cw:oe:cw3',"reactor: conversion\\nreactions: [INV]\\nenergy_port: cw",'R-301')""")
rep("wine:o power:ie cw:oe'),\nblock('DIS'","wine:o power:ie cw:oe cw3:oe'),\nblock('DIS'")
rep("en('Q15',","en('Q18','Heat of the sucrose inversion','R301.cw','CW.inv',q('Q18'),B+'the heat of reaction of INV in process/reactions.yaml, D-008'),\nen('Q15',")
rep("{id: ferm, direction: in, kind: energy},","{id: ferm, direction: in, kind: energy}, {id: inv, direction: in, kind: energy},")
rep("'the heats of reaction of process/reactions.yaml, D-008'","'the heats of reaction of FERM and GLYC in process/reactions.yaml, D-008'")
open(p,'w').write(s)
p='scripts/balance.py'; s=open(p).read()
rep("    q_ferm = -sum(e[k] * dh[k] for k in e) / 3600.0\n","    q_inv = -e[\"INV\"] * dh[\"INV\"] / 3600.0\n    q_ferm = -sum(e[k] * dh[k] for k in e) / 3600.0 - q_inv\n")
rep('"q_ferm": q_ferm,','"q_ferm": q_ferm, "q_inv": q_inv,')
rep('"Q17": c["q_cond"]}','"Q17": c["q_cond"], "Q18": d["q_inv"]}')
open(p,'w').write(s)
