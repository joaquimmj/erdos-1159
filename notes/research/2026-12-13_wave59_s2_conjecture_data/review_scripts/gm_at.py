import sys; sys.path.insert(0,'../../../../notes/research/2026-12-13_wave47_loweredge_decay/scripts')
from gmoment import logE_curve
for (p,C,spec,ss) in [(29,6,'icosa',[51]),(41,6,'icosa',[75,82]),(41,7,'icosa',[75,82]),(71,7,'icosa',[147]),(43,8,'octa',[79,81,86])]:
    cur=logE_curve(p,C,spec,3*p)
    print(p,C,spec,{s:round(cur.get(s,float('nan')),2) for s in ss}, 'max over s<=3p:',round(max(cur.values()),2))
