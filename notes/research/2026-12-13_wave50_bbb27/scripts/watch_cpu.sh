#!/bin/bash
# stop each solver (SIGINT, prints stats) once it has used LIMIT seconds of CPU
LIMIT=$1; shift
while true; do
  alive=0
  for pid in "$@"; do
    if [ -d /proc/$pid ]; then
      alive=1
      t=$(ps -o cputimes= -p $pid | tr -d ' ')
      if [ -n "$t" ] && [ "$t" -ge "$LIMIT" ]; then kill -INT $pid; fi
    fi
  done
  [ $alive = 0 ] && break
  sleep 20
done
echo done
