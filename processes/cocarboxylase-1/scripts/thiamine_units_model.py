"""Independent linear balance of the thiamine units through the cocarboxylase train (cross-check).
Per mol of fresh thiamine chloride hydrochloride fed. All yields are the model's parameters."""
import numpy as np
from scipy.linalg import expm

P = dict(
    melt={'TMP':0.372,'THDP':0.337,'TTP':0.150,'TETP':0.131},   # BASF Ex.1A HPLC area %, taken as mol shares, normalised
    k_h=(5.2837,2.9100,0.7629),   # 1/h at 343 K: TETP->TTP, TTP->THDP, THDP->TMP (fit to Ex.1B and Ex.3)
    t_h=1.0,
    ext_loss=0.005,    # esters to the organic phase
    wba_loss=0.005,
    sac={'THDP':dict(cut=0.80,head=0.05,strip=0.10),
         'TMP':dict(cut=0.005,head=0.0,strip=0.92),
         'TTP':dict(cut=0.0,head=0.9,strip=0.1),
         'TETP':dict(cut=0.0,head=0.9,strip=0.1)},
    cryst_yield=0.76, cake_recovery=0.995,
)
names=['TETP','TTP','THDP','TMP']
def melt_vec():
    s=sum(P['melt'].values()); return np.array([P['melt'][n]/s for n in names])
def hyd():
    k1,k2,k3=P['k_h']
    K=np.array([[-k1,0,0,0],[k1,-k2,0,0],[0,k2,-k3,0],[0,0,k3,0]])
    return expm(K*P['t_h'])
def solve():
    m=melt_vec(); H=hyd()
    pm=dict(zip(names,m))
    # recycle r (vector over names), per mol F
    r=np.zeros(4)
    for _ in range(500):
        # R101: TMP re-esterified: 62.4 % of recycled TMP
        rr=r.copy(); tmp=rr[3]
        conv={'THDP':pm['THDP'],'TTP':pm['TTP'],'TETP':pm['TETP']}
        rr[3]=tmp*pm['TMP']; rr[2]+=tmp*conv['THDP']; rr[1]+=tmp*conv['TTP']; rr[0]+=tmp*conv['TETP']
        melt=rr+m*1.0
        h=H@melt
        e=h*(1-P['ext_loss'])*(1-P['wba_loss'])
        new=np.zeros(4)
        for i,n in enumerate(names):
            new[i]=e[i]*P['sac'][n]['strip']
        if np.max(abs(new-r))<1e-14: break
        r=new
    cut=e[2]*P['sac']['THDP']['cut']
    prod=cut*P['cryst_yield']*P['cake_recovery']
    return dict(melt=melt,hyd=h,ext=e,recycle=r,cut=cut,prod_per_F=prod,nuclei=melt.sum())
if __name__=='__main__':
    s=solve(); print(s)
    print('yield per thiamine fed',s['prod_per_F'],'kg thia/kg prod',337.27/496.37/s['prod_per_F'])
