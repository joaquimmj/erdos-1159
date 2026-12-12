#!/bin/sh
# family-vs-random comparison under identical repair (ITERS=1000), one generator seed, one repair seed
export ITERS=1000
for p in 113 211 331 503; do
  r3=$(python3 -c "import math;print(round(math.log(6*$p,3)))")
  r2=$(python3 -c "import math;print(round(math.log(3*$p,2)))")
  k=$(python3 -c "import math;print(int(math.isqrt($p)))")
  rho=$(python3 -c "print(3.0/$p)")
  python3 scan.py rand $p 1 1 6 $rho
  python3 scan.py tern $p 1 1 6 $r3
  python3 scan.py terntheta $p 1 1 6 $r3
  python3 scan.py digit $p 1 1 6 2 $r2
  python3 scan.py mono $p 1 1 6 $k 3
  python3 scan.py dgraph $p 1 1 6 3
  python3 scan.py polar $p 1 1 6 3
  python3 scan.py polar $p 1 1 6 5
done
