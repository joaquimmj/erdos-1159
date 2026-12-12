import sys; sys.path.insert(0,'scratch/atk/W13-signedsat')
import cnfsig
case=sys.argv[1]; sv=sys.argv[2]; sb=sys.argv[3]=='1'
cnfsig.solve(int(sys.argv[4]),case,solver=sv,symbreak=sb)
