#!/bin/sh
# (1) baseline: pure random capped fill (seeded with one point), K = 6, 8
for p in 113 211 331 503 701 997; do for K in 6 8; do for s in 1 2 3; do
  printf "%s %s %s 1\n0 0 1\n" $p $K $s | FILL=1 ./repair | sed 's/^FILL/rand:fill/'
done; done; done
# (2) pure loads of ternary / binary linear sets against Bernoulli sets of the same size
for p in 113 331 997; do for r in 6 7 8; do
  for fam in tern terntheta; do
    python3 gen.py $fam $p 1 $r > pts.b3; n=$(wc -l < pts.b3)
    { echo "$p 1000000 1 $n"; cat pts.b3; } | ONLYLOADS=1 ./repair | sed "s/^LOADS/$fam:$r/"
    rho=$(python3 -c "print($n/($p*$p+$p+1))")
    python3 gen.py rand $p 1 $rho > pts.b3; n=$(wc -l < pts.b3)
    { echo "$p 1000000 1 $n"; cat pts.b3; } | ONLYLOADS=1 ./repair | sed "s/^LOADS/rand-same-size:$r/"
  done
done; done
rm -f pts.b3
