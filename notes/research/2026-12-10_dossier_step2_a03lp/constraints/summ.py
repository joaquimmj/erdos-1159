import sys, collections
SC='scratch/dos/constraints'
x={}
for l in open(f'{SC}/xccl_res.tsv'):
    w=l.rstrip('\n').split('\t'); x[(w[1],w[2])]=(w[7],float(w[-1]),w[9],w[10],w[11])
R=collections.defaultdict(dict)
for l in open(f'{SC}/kissat_res.tsv'):
    w=l.rstrip('\n').split('\t')
    _,sol,v,cs,i,nv,nc,st,su,sw,cv,cu,cw,pb=w
    R[(cs,i)][sol+':'+v]=(st,float(su),cv,float(cu) if cu!='-' else 0.0,int(pb))
print('item\txccl1.3 CPU\tvariant: solve_user+check_user=total (verdict) ratio_to_plain')
for key in sorted(R):
    xs=x.get(key)
    base=R[key].get('kissat:plain')
    bt=base[1]+base[3] if base else None
    parts=[]
    for v,r in sorted(R[key].items()):
        tot=r[1]+r[3]
        parts.append(f"{v} {r[1]:.0f}+{r[3]:.0f}={tot:.0f} ({r[0][:5]},{r[2]}){'' if bt is None else f' x{tot/bt:.2f}'}")
    print(f"{key[0]} #{key[1]}\t{xs[1] if xs else '-'} ({xs[0] if xs else ''})\t"+' | '.join(parts))
