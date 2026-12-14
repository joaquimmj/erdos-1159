import sys,subprocess,time; sys.path.insert(0,'../../../../notes/research/2026-12-13_wave47_loweredge_decay/scripts')
from gsat_size import prep, build
K='kissat'
p,C,B=map(int,sys.argv[1:4]); spec=sys.argv[4]; T=int(sys.argv[5])
d=prep(p,spec); cl,top=build(d,C,B)
fn=f'./{p}_{C}_{B}_{spec}.cnf'
open(fn,'w').write(f'p cnf {top} {len(cl)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in cl))
t=time.time(); r=subprocess.run(['nice','-n','19',K,'-q',f'--time={T}',fn],capture_output=True,text=True)
st=[l for l in r.stdout.splitlines() if l.startswith('s ')]
print(p,C,B,spec,'nP',d['nP'],st,'%.0fs'%(time.time()-t),flush=True)
