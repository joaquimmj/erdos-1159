import sys; sys.path.insert(0,'scratch/atk/W13-signedsat'); sys.path.insert(0,'/home/user/erdos-1159/src')
import cnfsig
for p,c in [(5,'A'),(5,'B'),(5,'C'),(7,'C'),(7,'A'),(7,'B')]:
    cnfsig.solve(p,c)
