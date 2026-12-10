import json,sys,glob
from real import realizable
from zint import zideal
from fq import Cfg,realizable_fq
from mat import lines_of
from sympy import primerange, factorint
def conf(pts,p):
    pts=[tuple(x) for x in pts]
    C=Cfg(len(pts),lines_of(pts,p))
    spec=[q for q in primerange(2,300) if realizable_fq(C,q)]
    try: rq=realizable(pts,p,0,timeout=200)
    except Exception as e: rq='timeout'
    try:
        out,_,_=zideal(pts,p,timeout=200)
        const=out.split('CONST')[1].split()[0] if 'CONST' in out else None
    except Exception: const='timeout'
    return spec,rq,const
if __name__=="__main__":
    for fn in sys.argv[1:]:
        best=None
        for l in open(fn):
            if l.startswith('{'):
                d=json.loads(l)
                if best is None or d.get('min',d.get('size'))<best.get('min',best.get('size')): best=d
        if not best: print(fn,'none'); continue
        p=best.get('p') or int(fn.split('PG2_')[1].split('_')[0]) if 'PG2_' in fn else best.get('p')
        spec,rq,const=conf(best['pts'],p)
        print(fn,'p',p,'size',len(best['pts']),'prof',best['prof'],'chars<300',spec,'C-realizable',rq,'Z-const(chart)',const, factorint(int(const)) if const and const.lstrip('-').isdigit() else '')
