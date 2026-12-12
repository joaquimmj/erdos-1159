import sys,glob,re
from geom import *; from param import *
R='/home/user/erdos-1159/'
W=R+'notes/research/2026-12-10_wave20_bmy_gadgets/W20-gadgets/'
L=[(11,R+'results/q11_cap4.txt')]+[(int(re.search(r'_p(\d+)',f).group(1)),f) for f in sorted(glob.glob(W+'nc4_p*.txt'))+sorted(glob.glob(W+'rnd_p*.txt'))]
for p,f in L:
    S=[norm(v,p) for v in load_coords(f)]; lines=mlines(S,p)
    (npar,dep),fr,st=best_plan(len(S),lines,int(sys.argv[1]))
    print(f.split('/')[-1],p,len(S),'params',npar,'depth',dep,flush=True)
