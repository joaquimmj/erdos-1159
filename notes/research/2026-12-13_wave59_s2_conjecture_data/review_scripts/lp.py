import ast
from fractions import Fraction as Fr
for ln in open('../../../../notes/research/2026-12-12_wave29_violcost/data/plevel_ilp.txt'):
    q,c,s,cost,rest=ln.split(' ',4); q,s,cost=int(q),int(s),int(cost); d=ast.literal_eval(rest); t=d['t']
    N=q*q+q+1
    ok=(sum(t)==N, sum(i*x for i,x in enumerate(t))==s*(q+1), sum(i*(i-1)*x for i,x in enumerate(t))==s*(s-1), 3*t[0]==cost)
    print(q,s,cost,ok)
# LP window: for which s is there t>=0 supported on {1,2,3,4} meeting three moments?
from scipy.optimize import linprog
import numpy as np
def g(y): return (0 if y%3==1 else 1)+(y-1)*(y-4)//2
for q in (13,17):
    N=q*q+q+1; win=[]
    for s in range(1,5*q):
        A=[[1]*(q+2),[i for i in range(q+2)],[i*(i-1) for i in range(q+2)]]
        b=[N,s*(q+1),s*(s-1)]
        r=linprog([g(i) for i in range(q+2)],A_eq=A,b_eq=b,bounds=[(0,None)]*(q+2),method='highs')
        f=(4*s*(q+1)-s*(s-1)-4*N)/2
        if r.status==0: win.append((s,round(r.fun,6),f))
    print(q,[w for w in win if w[1]<1e-9][0],[w for w in win if w[1]<1e-9][-1], [w for w in win if 18<=w[0]<=40])
