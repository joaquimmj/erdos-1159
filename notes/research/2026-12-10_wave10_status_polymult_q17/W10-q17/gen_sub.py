# sub-item CNF: an item (as dcnf) plus extra fixed points; extra = list of (mu,z). Same canonical layout as dcnf.build
# (fixed units in listed order), so xccl accepts it.  Sub-items obtained by fixing S on some 4-secant columns of M
# partition the item (each column mu in {0,1} u M has exactly 3 points of S among (mu,1..p-1)).
import sys,random,itertools
sys.path.insert(0,'/home/user/erdos-1159/compute/xcc')
import dcnf
from gen_item import rand_item
def build_sub(p,k,s,row,extra):
    c,fix,forb=dcnf.item(p,k,s,*row)
    fix=fix+[e for e in extra if e not in fix]
    X=lambda mu,z: mu*p+z+1
    pairs=lambda L: ','.join(f'{a}:{b}' for a,b in L) or '-'
    body=[dcnf.cl([X(*P)]) for P in fix]+[dcnf.cl([-X(*P)]) for P in forb]
    n=len(body); lb,ln=dcnf.line_block(p); n+=ln
    cols=[dcnf.column_block(p,mu,c[mu]) for mu in range(p)]; n+=sum(m for _,m in cols)
    head=f"c xccl-item p={p} c={','.join(map(str,c))} fix={pairs(fix)} forb={pairs(forb)}\np cnf {p*p} {n}\n"
    return head+''.join(body)+lb+''.join(b for b,_ in cols), c
if __name__=='__main__':
    p,k,s,seed,ncol,subseed=map(int,sys.argv[1:7])
    rng=random.Random(seed); row=rand_item(p,k,s,rng)
    c,_,_=dcnf.item(p,k,s,*row)
    M=[int(m) for m in row[1].split(',')] if row[1]!='-' else []
    cols=sorted(M)[:ncol]
    r2=random.Random(subseed); extra=[]
    for m in cols:
        extra+= [(m,z) for z in sorted(r2.sample(range(1,p),3))]
    txt,_=build_sub(p,k,s,row,extra)
    sys.stderr.write('ROW '+' '.join(row)+' EXTRA '+' '.join(f'{a}:{b}' for a,b in extra)+'\n')
    sys.stdout.write(txt)
