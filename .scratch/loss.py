import sys; sys.path.insert(0,'scripts')
import balance as b
s=b.material(); bag=b.total(s['bagasse']); c=b.cycle(bag)
hhv=(b.LHV_BAGASSE*bag+s['stack']['H2O']*b.LATENT_25)/bag
print(c['loss'], round(c['loss'],-1)*4000, bag*hhv/1e6, hhv)
