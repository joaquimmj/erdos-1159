for n in 7 6 5 4 1 2 3; do
  s=$(date +%s.%N); nice -n 10 timeout 1800 ${TOOLS:-tools}/kissat/build/kissat -q cnf/c$n.cnf cnf/c$n.drat --no-binary > cnf/c$n.out; rc=$?; e=$(date +%s.%N)
  echo "case $n kissat rc=$rc time=$(echo "$e-$s"|bc)" >> results.txt
  if [ $rc = 20 ]; then nice -n 10 timeout 1800 ${TOOLS:-tools}/drat-trim/drat-trim cnf/c$n.cnf cnf/c$n.drat > cnf/c$n.check; echo "case $n drat: $(grep '^s ' cnf/c$n.check)" >> results.txt; rm -f cnf/c$n.drat; fi
done
echo DONE >> results.txt
