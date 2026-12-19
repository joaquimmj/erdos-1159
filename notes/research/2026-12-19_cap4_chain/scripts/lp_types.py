#!/usr/bin/env python3
"""Linear program for limit type laws of cap-4 blocking sets, p = 1 mod 3 (memo 2026-12-19_cap4_chain, §4).
Usage : python3 -I lp_types.py            (scipy/HiGHS ; < 5 min)

Objet limite : loi x sur les types (R,B) = (nb de defauts de chaque couleur par un point exterieur),
a = lim t_couleur1/p, b = lim t_couleur2/p (couleur 2 = minoritaire au centre), d = a+b = lim D/p.
Tout est "a o(1) pres".  Les points de multiplicite non bornee sont des "rayons" (masse 0, 1er moment 0).

Contraintes au centre (c=0) : R = B mod 3, R+B >= 2 (Sel Th.2), et
 M  : masse 1, E R = a, E B = b, E R(R-1) + def1 = a^2, E B(B-1) + def2 = b^2, E RB + def3 = ab
 C2 : 2z <= d(d-2)                                   [Sel (21) ; d<3]
 C3 : z+3u1 <= a min(1,d+b-3), z+3u2 <= b min(1,d+a-3)  [Sel (23) ; d<3]
 C4 : 6d+4b >= 21 si d+b<4 ; 6d+4a >= 21 si d+a<4    [Prop. P / G lemme 3]
 C5 : z <= b(d+b-3) si d+b<4 ; z <= a(d+a-3) si d+a<4 [NEW : Wronskien a 3 termes, droite doublee]
 C6 : 4d+b >= 12 si d+b<4 ; 4d+a >= 12 si d+a<4      [NEW : lemme 3 mixte (F0,F1)]
 C7 : 7d >= 18 si d+b<4 et d+a<4                     [NEW : lemme 3 mixte (F1,F2)]
 C9 : P(B=0) >= (2/9)(3/2-b)_+^2, idem couleur 1     [Blokhuis a trous, W65 A'_1 ; optionnel]
 LEW: pour h>=4, E (N-h)_+^2 + def <= (d-5/2)^2 + 4d sqrt(3 E(N-h)_+)   [moment_mixte (18) ; conditionnel a Lewko v3]
Hors centre (c != 0), une seule couleur (Sel Th.4) : N = 2 mod 3, C2, moments, LEW.
"""
import numpy as np, sys, math
from scipy.optimize import linprog

def build_types(central=True, nfull=30, tail=(36,48,60,90,120,180,240,360,480,720,960,1500,3000)):
    T=[]
    if central:
        for R in range(nfull+1):
            for B in range(nfull+1-R):
                if R+B>=2 and (R-B)%3==0: T.append((R,B))
        for N in tail:
            for q in (0,0.25,0.5,0.75,1.0):
                R=int(round(q*N)); B=N-R
                while (R-B)%3: B+=1
                T.append((R,B))
    else:
        for N in range(2,nfull+1,3): T.append((0,N))
        for N in tail:
            M=N
            while M%3!=2: M+=1
            T.append((0,M))
    return sorted(set(T))

RHO=[i/10 for i in range(11)]
TAU0=[10.0**(-k/4) for k in range(-2,33)]
HS=(4,5,6,7,8,10,12,16,24,40,80,160,320)

class LP:
    def __init__(self, central=True):
        self.central=central
        self.types=build_types(central)
        self.nt=len(self.types); self.nr=len(RHO) if central else 1
        self.nv=self.nt+self.nr
        self.R=np.array([t[0] for t in self.types],float); self.B=np.array([t[1] for t in self.types],float)
        self.N=self.R+self.B
    def idx(self,t): return self.types.index(t)
    def solve(self,a,b,use,obj=None,lewko=False,d3_strict=True):
        """use : ensemble de noms de contraintes. Renvoie res ou None (irrealisable)."""
        d=a+b; nv=self.nv; nt=self.nt; R,B,N=self.R,self.B,self.N
        Aeq=np.zeros((6,nv)); 
        Aeq[0,:nt]=1; Aeq[1,:nt]=R; Aeq[2,:nt]=B; Aeq[3,:nt]=R*(R-1); Aeq[4,:nt]=B*(B-1); Aeq[5,:nt]=R*B
        if self.central:
            for k,r in enumerate(RHO): Aeq[3:,nt+k]=[r*r,(1-r)**2,r*(1-r)]
        else:
            Aeq[4,nt]=1
        beq=np.array([1,a,b,a*a,b*b,a*b],float)
        if not self.central:
            Aeq=Aeq[[0,2,4]]; beq=beq[[0,2,4]]
        Aub=[];bub=[]
        def row(): return np.zeros(nv)
        below3 = d<3-1e-9
        if self.central:
            iz=self.idx((1,1)); iu1=self.idx((3,0)); iu2=self.idx((0,3))
            if 'C2' in use and below3:
                r=row(); r[iz]=2; Aub.append(r); bub.append(d*(d-2))
            if 'C3' in use and below3:
                r=row(); r[iz]=1; r[iu1]=3; Aub.append(r); bub.append(a*min(1,d+b-3))
                r=row(); r[iz]=1; r[iu2]=3; Aub.append(r); bub.append(b*min(1,d+a-3))
            wb = d+b<4-1e-9; wa = d+a<4-1e-9   # fenetres k1<p (couleur 2 doublee), k2<p (couleur 1 doublee)
            if 'C4' in use:
                if wb and 6*d+4*b<21-1e-9: return None
                if wa and 6*d+4*a<21-1e-9: return None
            if 'C5' in use and below3:
                if wb: r=row(); r[iz]=1; Aub.append(r); bub.append(b*(d+b-3))
                if wa: r=row(); r[iz]=1; Aub.append(r); bub.append(a*(d+a-3))
            if 'C6' in use and below3:
                if wb and 4*d+b<12-1e-9: return None
                if wa and 4*d+a<12-1e-9: return None
            if 'C7' in use and below3:
                if wb and wa and 7*d<18-1e-9: return None
            if 'C9' in use:
                r=row(); r[:nt]=-(B==0).astype(float); Aub.append(r); bub.append(-(2/9)*max(0,1.5-b)**2)
                r=row(); r[:nt]=-(R==0).astype(float); Aub.append(r); bub.append(-(2/9)*max(0,1.5-a)**2)
        else:
            iz=self.idx((0,2))
            if 'C2' in use and below3:
                r=row(); r[iz]=2; Aub.append(r); bub.append(d*(d-2))
        if lewko:
            K=4*d*math.sqrt(3)
            for h in HS:
                M=np.maximum(N-h,0)
                for t0 in TAU0:
                    r=row(); r[:nt]=M*M-K*M/(2*math.sqrt(t0)); r[nt:]=1
                    Aub.append(r); bub.append(max(0,d-2.5)**2+K*math.sqrt(t0)/2)
        c=np.zeros(nv) if obj is None else np.asarray(obj,float)
        res=linprog(c,A_ub=np.array(Aub) if Aub else None,b_ub=np.array(bub) if bub else None,A_eq=Aeq,b_eq=beq,bounds=[(0,None)]*nv,method='highs')
        return res if res.status==0 else None

def min_d_central(lp,use,lewko=False,lo=2.40,hi=3.0,step=0.0025,bstep=0.0025):
    for d in np.arange(lo,hi+1e-9,step):
        for b in np.arange(d/2,0.3,-bstep):   # du cas equilibre vers le desequilibre
            if lp.solve(d-b,b,use,lewko=lewko) is not None: return round(d,5),round(b,5)
    return None
def min_d_noncentral(lp,use,lewko=False,lo=2.40,hi=3.0,step=0.0002):
    for d in np.arange(lo,hi+1e-9,step):
        if lp.solve(0,d,use,lewko=lewko) is not None: return round(d,5)
    return None

if __name__=='__main__':
    SEC=set(sys.argv[1:]) or {'1','2','3','4','5'}
    C=LP(True); NC=LP(False)
    print("types centre :",C.nt," hors centre :",NC.nt)
    print("\n== 1. Plus petit d realisable, classe centrale (grille 0.0025) ==")
    runs=[("moments seuls (support N>=2, residu)",set(),False),
          ("+ C2,C3  [Sel Th.5 : attendu 2.5092]",{'C2','C3'},False),
          ("+ C2,C3 + LEW [mm 7.1 : attendu 2.5119]",{'C2','C3'},True),
          ("+ C4 (Prop. P)  [attendu 21/8 = 2.625]",{'C2','C3','C4'},False),
          ("+ C5 (nouveau)",{'C2','C3','C4','C5'},False),
          ("+ C6,C7 (lemme mixte)  [attendu 8/3]",{'C2','C3','C4','C5','C6','C7'},False),
          ("+ C9 + LEW (tout)",{'C2','C3','C4','C5','C6','C7','C9'},True)]
    for lab,use,lew in (runs if '1' in SEC else []):
        print(f"  {lab:44s}: (d,b) = {min_d_central(C,use,lew)}",flush=True)
    if '1b' in SEC:
        lab,use,lew=runs[-1]
        print(f"  {lab:44s}: (d,b) = {min_d_central(C,use,lew,lo=2.60)}",flush=True)
    print("\n== 2. Plus petit d realisable, classes non centrales (une couleur, N = 2 mod 3) ==")
    for lab,use,lew in [] if '2' not in SEC else [("moments seuls",set(),False),("+ C2  [Sel Th.4 : attendu 2.6103]",{'C2'},False),("+ C2 + LEW [mm 7.1 : attendu 2.6109]",{'C2'},True)]:
        print(f"  {lab:44s}: d = {min_d_noncentral(NC,use,lew)}",flush=True)
    ALL={'C2','C3','C4','C5','C6','C7','C9'}
    print("\n== 3. Centre : intervalle de b realisable et intervalle de z = P(1,1), toutes contraintes + LEW ==")
    iz=C.idx((1,1)); o=np.zeros(C.nv); o[iz]=1
    for d in ((2.67,2.70,2.75,2.80,2.90,2.9999,3.0) if '3' in SEC else ()):
        bs=[b for b in np.arange(0.6,d/2+1e-9,0.02) if C.solve(d-b,b,ALL,lewko=True) is not None]
        if not bs: print(f"  d={d:.4f} : irrealisable"); continue
        zmin=min(C.solve(d-b,b,ALL,obj=o,lewko=True).fun for b in bs[::3]+[bs[-1]]); zmax=max(-C.solve(d-b,b,ALL,obj=-o,lewko=True).fun for b in bs[::3]+[bs[-1]])
        print(f"  d={d:.4f} : b dans [{min(bs):.2f},{max(bs):.2f}]  (region I : b<4-d={4-d:.2f}) ; z dans [{zmin:.4f},{zmax:.4f}]",flush=True)
    print("\n== 4. Hors centre : intervalle de z = P(N=2), C2 + LEW ==")
    iz=NC.idx((0,2)); o=np.zeros(NC.nv); o[iz]=1
    for d in ((2.62,2.70,2.80,2.90,2.9999,3.0) if '4' in SEC else ()):
        r1=NC.solve(0,d,{'C2'},obj=o,lewko=True); r2=NC.solve(0,d,{'C2'},obj=-o,lewko=True)
        print(f"  d={d:.4f} : "+("irrealisable" if r1 is None else f"z dans [{r1.fun:.4f},{-r2.fun:.4f}]"))
    print("\n== 5. Loi extremale au nouveau minimum central d=8/3, a=b=4/3 (toutes contraintes + LEW, z maximal) ==")
    r=C.solve(4/3,4/3,ALL,obj=-np.eye(C.nv)[C.idx((1,1))],lewko=True) if '5' in SEC else None
    if r is None: print("  irrealisable ou section non demandee")
    else:
        for i in np.argsort(-r.x[:C.nt])[:12]:
            if r.x[i]>1e-7: print(f"   type {C.types[i]} : {r.x[i]:.5f}")
        print("   masse des rayons (deficit a l'infini) :",round(float(r.x[C.nt:].sum()),6))
