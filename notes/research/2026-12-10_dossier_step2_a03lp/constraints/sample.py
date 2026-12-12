import random, sys
def expand(f):
    idx=[]
    for t in open(f).read().split():
        a,_,b=t.partition('-'); idx+=range(int(a),int(b or a)+1)
    return idx
random.seed(20261210)
out=[]
for ks,d,n in [('726','y726',4),('727','y727',4),('728','y728',4),('725','x725',2)]:
    idx=expand(f'/home/user/erdos-1159/compute/{d}/todo.txt')
    rows=open(f'{sys.argv[1]}/rows_{ks}.tsv').read().split('\n')
    for i in random.sample(idx,n): out.append(ks[0]+'-'+ks[1:]+'\t'+rows[i])
print('\n'.join(out))
