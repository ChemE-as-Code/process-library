import sys,yaml; sys.path.insert(0,'scripts')
import balance as b
s=b.material(); f=yaml.safe_load(open('process/flowsheet.yaml'))
MW={c['id']:c['molar_mass'] for c in yaml.safe_load(open('process/materials.yaml'))['components']}
def mass(d):
    v=d['composition']['values']
    if d['composition']['basis']!='mass_fraction':
        t=sum(x*MW[k] for k,x in v.items()); v={k:x*MW[k]/t for k,x in v.items()}
    return {k:x*d['flow']['value'] for k,x in v.items()}
S={x['id']:mass(x['state']['design']) for x in f['streams'] if 'composition' in x['state'].get('design',{})}
M=dict(S2='evaporated',S3='makeup',S5='bagasse',S6='juice',S9='cake',S10='clear',S11='must',S17='gas',S18='wine',S20='vent',S21='scrub_liquor',S22='cream',S24='dilution',S26='column_feed',S27='phlegm',S29='hydrous',S30='phlegmasse',S32='regenerate',S33='product',S34='vinasse',S39='ash')
w=(0,)
for k,n in M.items():
    for c in set(S[k])|set(s[n]):
        a=S[k].get(c,0); z=s[n].get(c,0)
        if n=='ash': break
        w=max(w,(abs(a-z)/sum(s[n].values()),k,c,a,z))
print(w); 
for k in ('S9','S11','S18','S22','S27','S29','S33','S32','S34','S20'):
    t=sum(S[k].values()); print(k,round(t,1),{c:round(100*v/t,3) for c,v in S[k].items() if v/t>1e-6})
C=lambda m:sum(m.get(c,0)*n*12.011/MW[c] for c,n in dict(SUC=12,HEX=6,FIB=6,NSO=6,YST=6,ETOH=2,GLY=3,HAC=2,CO2B=1).items())
ci=C(S['S1'])
for k in ('S33','S20','S38','S34','S9'): print(k,'C %',round(100*C(S[k])/ci,2))
