T=${TOOLS:-tools}
for f in cnf/m*.cnf; do
  s=$(date +%s); nice -n 10 timeout 1800 $T/cadical/build/cadical -q --no-binary $f ${f%.cnf}.drat > ${f%.cnf}.log; rc=$?; e=$(date +%s)
  d=NA; if [ $rc = 20 ]; then d=$(nice -n 10 $T/drat-trim/drat-trim $f ${f%.cnf}.drat -t 20000 | tr -d '\r' | grep '^s ' | tail -1); fi
  echo "$f rc=$rc t=$((e-s))s cnf=$(sha256sum $f|cut -c1-16) drat=[$d]" >> results.txt
  rm -f ${f%.cnf}.drat
done
echo DONE >> results.txt
