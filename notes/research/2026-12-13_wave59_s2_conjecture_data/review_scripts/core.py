import sys
fn,nbase,npre=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
deps={}; cid=0; nohint=0; nohint_nontriv=0; lastp=None
for l in open(fn):
    t=l.split()
    if not t: continue
    if t[0]=='f': cid=int(t[1]); continue
    if t[0]=='p':
        cid+=1; d=[]
        toks=t[1:]
        for i,x in enumerate(toks):
            if x.lstrip('-').isdigit():
                nxt=toks[i+1] if i+1<len(toks) else ''
                if nxt in ('*','d'): continue
                d.append(int(x))
        deps[cid]=d
    elif t[0]=='rup':
        cid+=1; s=l.split(';')
        h=[int(x) for x in s[1].split()] if len(s)>1 else []
        if not h:
            nohint+=1
            if s[0].strip()!='rup >= 0': nohint_nontriv+=1; h=None
        deps[cid]=h
    elif t[0]=='conclusion': final=int(t[-1])
# core
core=set(); st=[final]; unknown=0
while st:
    c=st.pop()
    if c in core: continue
    core.add(c)
    if c<=nbase: continue
    d=deps.get(c)
    if d is None: unknown+=1; continue
    st.extend(d)
pre=set(range(nbase+1,nbase+npre+1))
print("final",final,"core",len(core),"hintless rup",nohint,"nontrivial hintless",nohint_nontriv,"core nodes w/ unknown deps",unknown)
print("preamble (agg) rows in core:",sorted(core&pre)[:20], len(core&pre))
