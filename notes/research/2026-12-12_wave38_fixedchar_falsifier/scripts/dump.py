import sys; from pg3 import PG
q=int(sys.argv[1]); G=PG(q)
with open(sys.argv[2],'w') as f:
    f.write(f"{G.N} {q+1}\n")
    for l in G.lines: f.write(" ".join(map(str,l))+"\n")
