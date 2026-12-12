import sys, math
def pgl(q): return q**3*(q**3-1)*(q**2-1)
for fn,q in [('m5.txt',5),('m7.txt',7),('m8.txt',8),('m9.txt',9)]:
    try: L=[l.split() for l in open(fn) if not l.startswith('#') and l.strip()]
    except: continue
    if not L: continue
    G=pgl(q); tot=0; totm=0; E=0; Em=0; E4=0
    print(f"q={q} |PGL|={G}")
    for s,a,mn,w,wm in L:
        s=int(s); M=G*float(w); Mm=G*float(wm)
        tot+=float(w); totm+=float(wm); E+=M*2**-s; Em+=Mm*2**-s; E4+=M*4**-s
        print(f"  s={s:3d} M/|PGL|={float(w):9.4f} Mmin/|PGL|={float(wm):8.4f} log2M={math.log2(M):6.2f} log2M-s={math.log2(M)-s:6.2f}")
    print(f"  sum M/|PGL|={tot:.3f} sum Mmin/|PGL|={totm:.3f}  E_1/2[#all]={E:.3g} E_1/2[#min]={Em:.3g} E_1/4[#all]={E4:.3g}")
