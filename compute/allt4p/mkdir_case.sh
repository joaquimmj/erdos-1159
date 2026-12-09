#!/bin/bash
# usage: bash compute/allt4p/mkdir_case.sh K S  -> creates compute/c<K><S>_p/{run.sh, items.sha}
K=$1; S=$2; DIR=compute/c$K${S}_p; [ -e $DIR ] && { echo "$DIR exists: refusing"; exit 1; }; mkdir -p $DIR
python3 compute/allt4p/mkcasep.py $K $S | sha256sum | cut -c1-16 > $DIR/items.sha
printf '#!/bin/bash\n# case %s-%s, pruned all-t4 split: see compute/allt4p/NOTE.md\nexec bash compute/allt4p/run_case.sh %s %s %s "$@"\n' $K $S $K $S $DIR > $DIR/run.sh
echo "$DIR: $(python3 compute/allt4p/mkcasep.py $K $S | wc -l) items, sha $(cat $DIR/items.sha)"
