import json,random,subprocess
from indep import *
import mk_sing
D='scratch/atk/W2-pclosed-test/'
def poly(P): return '+'.join(f'{c}*T^{i}*m^{j}' for (i,j),c in P.items()) or '0'
def sing(p,A,B):
    s=mk_sing.script(7,[0],0) if False else None
    txt=f'''LIB "primdec.lib";
ring r={p},(T,m),dp; poly A={poly(A)}; poly B={poly(B)};
ideal I=A,B; ideal J=std(I); vdim(J); ideal R=std(radical(I)); vdim(R);
poly tr=diff(A,T)+diff(B,m); poly de=diff(A,T)*diff(B,m)-diff(A,m)*diff(B,T);
poly pr=1; int k; for(k=1;k<{p};k++){{pr=pr*(k*tr^2-(1+k)^2*de);}}
list L=minAssGTZ(I); int i; int nrat=0; int nnr=0; int bad=0; int degen=0;
for(i=1;i<=size(L);i++){{ ideal Pp=std(L[i]); int dg=vdim(Pp);
  if(dg==1){{nrat++;}} else {{nnr=nnr+dg;}}
  if(reduce(de,Pp)==0){{degen=degen+dg;}} else {{ if(reduce(pr,Pp)!=0){{bad=bad+dg;}} }}
  kill dg; kill Pp;}}
nrat; nnr; degen; bad; quit;'''
    open('u.sing','w').write(txt)
    o=subprocess.run(['Singular','-q','u.sing'],capture_output=True,text=True,timeout=300).stdout.split()
    return [int(x) for x in o if x.lstrip('-').isdigit()]
seen=set()
for fn in ['r7.jsonl','m7.jsonl']:
  for l in open(D+fn):
    r=json.loads(l); p=r['q']; S=r['S']
    if p!=7 or len(S)!=13 or r['pclosed']: continue
    pts,lines=pg(p); b,m,c=info(S,lines)
    if not m or c!=6 or tuple(S) in seen: continue
    seen.add(tuple(S))
    tg=tangents(S,lines); Qs={}
    for Qi,tl in tg: Qs.setdefault(Qi,tl)
    res=[]
    for Qi,tl in Qs.items():
        A,B=foliation(p,S,pts,lines,Qi,tl,random.Random(Qi))
        res.append((Qi,sing(p,A,B),pclosed(A,B,p)[0]))
    ok=all(v[0]==v[1] and v[4]==0 and v[5]==0 for _,v,_ in res)
    if ok or any(v[0]==v[1] and v[4]==0 and v[5]==0 for _,v,_ in res):
        Ss=set(S); ld=[len([i for i in L if i in Ss]) for L in lines]
        from collections import Counter
        print(fn,'S',S,'spec',dict(Counter(ld)),'ALLCHARTS_OK' if ok else 'partial',[(Q,v,pc) for Q,v,pc in res],flush=True)
print('checked',len(seen))
