import sys,time
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave8_flag_redei/W8-flag')
from flag import Flag,tvec
q=int(sys.argv[1])
for s in map(int,sys.argv[2].split(',')):
    ts=[t3 for t3 in range(400) if tvec(q,s,t3)]
    print('s',s,'t3 values',len(ts),ts[:3],ts[-3:],flush=True)
    t=tvec(q,s,ts[len(ts)//2]); t0=time.time()
    F=Flag(q,s,t,star=False,offstar=False)
    print(' size',F.size(),'Pin',len(F.Pin),'Pout',len(F.Pout),{i:len(F.Ms[i]) for i in (1,2,3,4)},round(time.time()-t0,1),flush=True)
