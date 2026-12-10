import random
from chk import *
from run4 import G_from_fibres
random.seed(5)
def Rok(E,p):
    G,d=G_from_fibres(E,p); return all(j<=d-i for (i,j) in G)
def iscode(E,p):
    return all(sum(e*pow(m,j,p)*pow(c,k,p) for m in range(p) for c,e in E[m].items())%p==0 for j in range(p) for k in range(p) if j+k<=p-2)
for p in [5,7]:
    a=b=0
    for t in range(30):
        w={(x,y):random.choice([0,0,1,1,2]) for x in range(p) for y in range(p)}
        E=[{c:sum(w[(x,(m*x+c)%p)] for x in range(p)) for c in range(p)} for m in range(p)]
        E=[{c:v for c,v in e.items() if v} for e in E]
        a+= Rok(E,p) and iscode(E,p)
        # random constant-rowsum non-structured
        d=random.randint(3,8); E2=[]
        for m in range(p):
            e={}
            for _ in range(d): c=random.randrange(p); e[c]=e.get(c,0)+1
            E2.append(e)
        b+= (Rok(E2,p)==iscode(E2,p))
    print(p,'radon images pass R&code',a,'/30; random: R<->code agree',b,'/30')
# B1 counterexample: e=1 on whole parallel class m0, 0 elsewhere
p=5; E=[{} for m in range(p)]; E[2]={c:1 for c in range(p)}
print('counterexample codeword?',iscode(E,p),'row sums',[sum(e.values()) for e in E])
