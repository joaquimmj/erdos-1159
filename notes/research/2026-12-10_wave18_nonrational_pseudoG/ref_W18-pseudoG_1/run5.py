from chk import *
for p in [5,7,11,13,17,19,23,29,31]:
    G={(0,0):1}
    for x in range(1,p): G=bmul(G,{(1,0):1,(0,1):x,(0,0):(-x*x)%p},p)
    res=G_only_analysis(G,p,4)
    print(p,'d',res['d'],'R',res['R'],'S',res['S'],'maxe',res['maxe'],'y',res['y'][:4],'V',res.get('V'),'sumy',sum(res['y']))
