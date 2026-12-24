import chemicals as c
from chemicals.reaction import *
for n in ('50-99-7','492-62-6','492-61-5','57-48-7','57-50-1'):
    print(n,Hfs(n),Hfl(n),Hfg(n),Hfs_methods(n),Hfg_methods(n))
