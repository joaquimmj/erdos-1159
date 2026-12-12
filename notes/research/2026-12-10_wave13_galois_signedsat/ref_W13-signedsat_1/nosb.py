import sys,time,threading; sys.path.insert(0,'scratch/atk/W13-signedsat'); sys.path.insert(0,'/home/user/erdos-1159/src')
from cnfsig import build
from pysat.solvers import Solver
c=sys.argv[1]
cnf,pts,lines,val=build(7,c,symbreak=False)
s=Solver(name='glucose4',bootstrap_with=cnf.cl)
tm=threading.Timer(330,lambda:s.interrupt());tm.start()
t=time.time();r=s.solve_limited(expect_interrupt=True);tm.cancel()
print(7,c,'nosymbreak glucose',r,round(time.time()-t,1))
