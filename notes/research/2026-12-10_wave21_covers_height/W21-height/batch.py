import sys,glob,json,re,os
from analyze import *
R='/home/user/erdos-1159/'
files=[]
files+= [(7,R+'results/q7_cap4.txt'),(11,R+'results/q11_cap4.txt'),(5,R+'drafts/barriers_note/witnesses/PG2_5_cap4_9pts.txt')]
files+= [(7,f) for f in sorted(glob.glob(R+'results/test_sets/q7_cap4_*.txt'))]
W=R+'notes/research/2026-12-10_wave20_bmy_gadgets/W20-gadgets/'
for f in sorted(glob.glob(W+'nc4_p*.txt'))+sorted(glob.glob(W+'rnd_p*.txt')):
    files.append((int(re.search(r'_p(\d+)',f).group(1)),f))
C=R+'notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/'
sel=sys.argv[1] if len(sys.argv)>1 else 'base'
if sel=='cap5':
    files=[]
    seen=set()
    for f in sorted(glob.glob(C+'*.txt')):
        m=re.search(r'PG2_(\d+)_cap5_s(\d+)_(\d+)',f); p,s,k=map(int,m.groups())
        if (p,s) in seen: continue   # one per (p,s)
        seen.add((p,s)); files.append((p,f))
out=open('out_%s.jsonl'%sel,'w')
for p,f in files:
    try:
        r,_=analyze(load_coords(f),p,os.path.basename(f),maxtry=400)
    except Exception as e:
        r={'label':f,'err':repr(e)}
    r.pop('profile',None) if sel=='cap5' else None
    print(json.dumps(r),flush=True); out.write(json.dumps(r)+'\n'); out.flush()
