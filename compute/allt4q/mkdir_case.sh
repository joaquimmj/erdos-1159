#!/bin/bash
# usage: bash compute/allt4q/mkdir_case.sh K S  -> creates compute/c<K><S>_q/{run.sh, items.sha}
K=$1; S=$2; DIR=compute/c$K${S}_q; [ -e $DIR ] && { echo "$DIR exists: refusing"; exit 1; }; mkdir -p $DIR
python3 compute/allt4q/mkcaseq.py $K $S | sha256sum | cut -c1-16 > $DIR/items.sha
printf '#!/bin/bash\n# case %s-%s, all t4, kept P0 types, --clsvec --drop pt: see compute/allt4q/NOTE.md\nexec bash compute/allt4q/run_case.sh %s %s %s "$@"\n' $K $S $K $S $DIR > $DIR/run.sh
echo "$DIR: $(python3 compute/allt4q/mkcaseq.py $K $S | wc -l) items, sha $(cat $DIR/items.sha)"
