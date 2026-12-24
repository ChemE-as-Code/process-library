import chemicals as c
for cas in ['12185-10-3','7723-14-0','16752-60-6','1314-56-3','7664-38-2','7732-18-5']:
    print(cas)
    for f in (c.Hfg,c.Hfs,c.Hfl,c.S0g,c.S0s):
        try: print(' ',f.__name__,f(cas),getattr(c,f.__name__+'_methods')(cas))
        except Exception as e: print(' ',f.__name__,'ERR',e)
    for f in ('Tm','Tb','Hfus','Tt'):
        try: print(' ',f,getattr(c,f)(cas))
        except Exception as e: print(' ',f,e)
import CoolProp.CoolProp as CP
print(CP.PropsSI('H','P',80e5,'Q',1,'Water'),CP.PropsSI('T','P',80e5,'Q',1,'Water'),CP.PropsSI('H','P',85e5,'T',378.15,'Water'))
