import pickle,collections,numpy as np
rows=pickle.load(open('rows.pkl','rb'))
for p in sorted(set(r['p'] for r in rows)):
    R=[r for r in rows if r['p']==p]
    ss=sorted(set(r['s'] for r in R))
    print(f"p={p} n={len(R)} sizes {ss[0]}..{ss[-1]} ({ss[0]/p:.2f}p..{ss[-1]/p:.2f}p) missing:{[x for x in range(ss[0],ss[-1]+1) if x not in ss]}")
    for m in (2,3,4,5,6):
        for i in range(5):
            vals=collections.Counter(r['t'][i]%m for r in R)
            if len(vals)==1 and len(R)>3: print('   const residue t%d mod %d ='%(i+1,m),vals)
# per size, ranges of t5 and t1
print()
for p in (13,17,19,23):
    R=[r for r in rows if r['p']==p]
    print('p',p)
    for s in sorted(set(r['s'] for r in R)):
        Rs=[r for r in R if r['s']==s]
        t=np.array([r['t'] for r in Rs])
        print(f"  s={s} n={len(Rs)} t1 {t[:,0].min()}-{t[:,0].max()} t5 {t[:,4].min()}-{t[:,4].max()} t2 {t[:,1].min()}-{t[:,1].max()} cover5 {sum(r['cover5'] for r in Rs)} maxconc5 {max(r['maxconc5'] for r in Rs)}")
