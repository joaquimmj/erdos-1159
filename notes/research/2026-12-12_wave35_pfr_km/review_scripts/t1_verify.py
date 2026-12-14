from indep import *
# 1. verify cap and blocking of all prime sets independently
for f in sorted(glob.glob(D+"set_q*_C*_s*.json")):
    d=json.load(open(f)); q=d["q"]
    if q in (9,27): continue
    L=load_vec(q,d["points"])
    print(f.split('/')[-1], "N",len(d["points"]),"min",L.min(),"max",L.max(),"ok",L.min()>=1 and L.max()<=d["C"])
