import math, sys
def feasible(q,s,prime=True,sw=True):
    N=q*q+q+1
    F2=-(s*s-(4*q+5)*s+4*N)
    if F2<0 or F2%2: return False,'f<0'
    f=F2//2
    cls='A' if (s-(1-q))%3==0 else ('B' if (s-1)%3==0 else 'C')
    reasons=set()
    for t2 in range(f+1):
        t3=f-t2
        x=s*(q+1)-N-t2-2*t3
        if x%3 or x<0: reasons.add('t4int/neg'); continue
        t4=x//3; t1=N-f-t4
        if t1<0: reasons.add('t1neg'); continue
        if cls=='C':
            if f<1: continue
            if t2>=1 and t3+(t2-1)/2<q-1: reasons.add('Cloc1'); continue
            if t3>=1 and t2+(t3-1)/2<q-2: reasons.add('Cloc2'); continue
        if cls=='B':
            if (q-1)*t2+(q-2)*t3<N-s: reasons.add('Bcov'); continue
            if q%3==1 and t2>=1 and (t2-1)+t3/2<q-1: reasons.add('Bloc'); continue
            if q%3==2 and t3>=1 and (t3-1)+t2/2<q-2: reasons.add('Bloc'); continue
            if sw and prime:
                eps=0
                while (2/9)*(eps+1)**2<=s: eps+=1
                if f<=1.5*(q+1)-eps: reasons.add('SW'); continue
        if cls=='A':
            if (q-1)*t2+(q-2)*t3<N-s: reasons.add('Acov'); continue
            if q%3==1 and t3>=1 and (t3-1)+t2/2<q-2: reasons.add('Aloc'); continue
            if q%3==2 and t2>=1 and (t2-1)+t3/2<q-1: reasons.add('Aloc'); continue
            if prime and f<1.5*(q+1): reasons.add('Blokhuis'); continue
            if (not prime) and f<min(2*q-2,q+math.sqrt(q)+1): reasons.add('Bruen'); continue
        return True,(cls,f,t2,t3,t1,t4)
    return False,(cls,f,sorted(reasons))
if __name__=='__main__':
    for q in [int(a) for a in sys.argv[1:]]:
        lo=math.ceil(((4*q+5)-math.sqrt(24*q+9))/2); hi=math.floor(((4*q+5)+math.sqrt(24*q+9))/2)
        surv=[];exc=[]
        for s in range(lo,hi+1):
            ok,info=feasible(q,s)
            (surv if ok else exc).append((s,info if not ok else info[0]))
        print(q,'Boros',lo,hi,'survive',[a for a,_ in surv][:3],'..',[a for a,_ in surv][-3:],'n=',len(surv),'excluded:',exc)
