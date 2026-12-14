import sys, time, random
sys.path.insert(0,'.')
from indep import *
R='../../../../'
def summ(label, Fd, S, lines=None, nullrng=None):
    t=time.time()
    ld = loads(Fd,S); C=max(ld)
    assert min(ld)>=1, 'not blocking'
    res = analyse(Fd,S,C,lines,nullrng)
    q=Fd.q; thr=5*q/9
    adm=[r for r in res if r['adm']]
    ba=max(adm,key=lambda r:r['aligned'],default=None)
    b=max(res,key=lambda r:r['aligned'] if r['d0']>0 else 0,default=None)
    pure=max([r['aligned'] for r in res if r['d0']==0],default=0)
    ratio=max([r['aligned']/r['B'] for r in adm],default=0)
    nl=max([r['null'] or 0 for r in res],default=0)
    print(label,'q',q,'C',C,'s',len(S),'thr %.2f'%thr,
      'adm_best',(ba['aligned'],ba['d0'],round(ba['B'],2),ba['ncls']) if ba else None,
      'any_best',(b['aligned'],b['d0'],b['adm']) if b else None,'pure',pure,'maxratio %.3f'%ratio,'null',nl,
      'maxadmclass',max([r['ncls'] for r in adm],default=0),'%.0fs'%(time.time()-t),flush=True)
if __name__=='__main__':
    for f,q in [('results/q7_cap4.txt',7),('results/q11_cap4.txt',11)]:
        Fd=F(q); summ(f,Fd,readset(R+f,Fd),nullrng=random.Random(1))
    Fd,S=S_A(9); summ('S_A(9)',Fd,S,nullrng=random.Random(1))
