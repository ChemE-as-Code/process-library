import os
R=os.environ['R']
p=R+'/.scratch/gen.py'; s=open(p).read()
a="'LOSS.in','water',pressure=atm))"; assert a in s
s=s.replace(a,"""'LOSS.in','water',pressure=atm,flow=(Q['S41']['flow'],'assumed','scripts/balance.py: equal to the make-up S40, D-011'),comp=(W,'given','water vapour')))""")
open(p,'w').write(s)
p='scripts/balance.py'; s=open(p).read()
s=s.replace('    streams["S40"] = {"flow": round(c["loss"], 1)}\n','    streams["S40"] = streams["S41"] = {"flow": round(c["loss"], 1)}\n'); open(p,'w').write(s)
