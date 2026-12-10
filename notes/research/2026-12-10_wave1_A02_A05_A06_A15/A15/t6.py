from t4 import *
import random
def redei_set(f,p):
    U=[(x,f[x],1) for x in range(p)]
    D=set()
    for a in range(p):
        for b in range(a+1,p):
            D.add(((f[b]-f[a])*pow(b-a,p-2,p))%p)
    S=U+[norm((1,m,0),p) for m in D]
    return S
if __name__=="__main__":
  random.seed(1)
  for p in [7,11]:
      for trial in range(3):
          f=[random.randrange(p) for _ in range(p)]
          S=redei_set(f,p); L=loads(S,p)
          n=len(S); print('p',p,'n',n,'minload',min(L.values()),'cap',max(L.values()))
          if n-p-1<p:
              comps,om,d=theta_of(S,p)
              print('  pclosed',pclosed(comps,p)[0])
