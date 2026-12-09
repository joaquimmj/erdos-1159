#!/bin/bash
# case 6-25, all t4, kept P0 types, --clsvec --drop pt: see compute/allt4q/NOTE.md
export SC=${SC:-1800} CC=${CC:-3000} BUDGET=${BUDGET:-15000}
exec bash compute/allt4q/run_case.sh 6 25 compute/c625_q "$@"
