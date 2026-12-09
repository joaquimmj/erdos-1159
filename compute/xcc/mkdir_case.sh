#!/bin/bash
# usage (repo root): bash compute/xcc/mkdir_case.sh K S  -> compute/x<K><S>/{run.sh, items.sha} for compute.yml (name x<K><S>)
K=$1; S=$2; DIR=compute/x$K$S; [ -e $DIR ] && { echo "$DIR exists: refusing"; exit 1; }; mkdir -p $DIR
python3 compute/allt4q/mkcaseq.py $K $S | sha256sum | cut -c1-16 > $DIR/items.sha
printf '#!/bin/bash\n# case %s-%s by the xcc route (xccl + lrat-check on the direct CNF): see compute/xcc/NOTE.md\nCASE=%s-%s DIR=%s exec bash compute/xcc/run.sh "$@"\n' $K $S $K $S $DIR > $DIR/run.sh
echo "$DIR: $(python3 compute/allt4q/mkcaseq.py $K $S | wc -l) items, sha $(cat $DIR/items.sha)"
