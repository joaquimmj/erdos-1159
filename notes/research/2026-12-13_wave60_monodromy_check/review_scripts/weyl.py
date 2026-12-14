from math import gcd
import itertools
def reps(x,y,n):
    """all (s,t) 0<s<t<n such that H_{s,t} equals a Weyl image of H_{x,y} (exponent vector (x,y,0))"""
    out=set()
    for w in range(1,n):
        if gcd(w,n)!=1: continue
        for perm in itertools.permutations((x,y,0)):
            a,b,c=[(w*z)%n for z in perm]
            s,t=(a-c)%n,(b-c)%n
            for (S,T) in [(s,t),(t,s)]:
                if 0<S<T: out.add((S,T))
    return sorted(out)
for r in [3,4,5,6,7]:
    q=3**r; n=q-1
    R=reps(1,3,n)
    good=[(s,t) for (s,t) in R if (s*t*(t-s))%3!=0 and gcd(s,t)==1]
    good_nogcd=[(s,t) for (s,t) in R if (s*t*(t-s))%3!=0]
    mw=min((max(s,t) for s,t in good),default=None)
    print(q, "n/3=%.1f n/4=%.1f"%(n/3,n/4), "min width among 3-free reps:",mw, "small 3-free reps:",[x for x in good if max(x)<=n/3][:5], "small any:",[x for x in R if max(x)<=12])
