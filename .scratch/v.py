from chemicals import Hfs,Hfl,Hfg,Hfs_methods
for n,c in dict(suc='57-50-1',glc='50-99-7',fru='57-48-7').items(): print(n,Hfs(c),Hfs_methods(c))
print('NO2',Hfg('10102-44-0'),'CO2',Hfg('124-38-9'),'H2O',Hfg('7732-18-5'),'eth l,g',Hfl('64-17-5'),Hfg('64-17-5'))
from chemicals import MW
for c in ['7732-18-5','57-50-1','50-99-7','7447-40-7','7631-86-9','1305-78-8','7664-93-9','10102-44-0']: print(c,MW(c))
