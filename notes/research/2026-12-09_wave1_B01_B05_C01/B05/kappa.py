# lower-bound constant kappa(rho) for Alon's random family with keep-prob rho:
# no hitting set with all |S cap A_l| < kappa*ln q  (whp), where x solves D(x||rho) = -ln(1-rho), kappa = x/(-ln(1-rho))
import math
def D(x,r): 
    t = x*math.log(x/r) if x>0 else 0
    return t + ((1-x)*math.log((1-x)/(1-r)) if x<1 else 0)
for r in [0.5,0.3,0.2,0.1,0.05,0.01,0.001,1e-4]:
    rp=-math.log(1-r); lo,hi=r,1.0
    if D(1-1e-15,r)<=rp: x=1.0
    else:
        for _ in range(200):
            mid=(lo+hi)/2
            if D(mid,r)<rp: lo=mid
            else: hi=mid
        x=lo
    print(f"rho={r:<7} kappa={x/rp:.4f}   (e={math.e:.4f})")
