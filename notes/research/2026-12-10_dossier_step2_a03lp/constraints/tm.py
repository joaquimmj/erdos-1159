#!/usr/bin/env python3
# tm.py OUTFILE LIMIT cmd... : run cmd (stdout+stderr to OUTFILE) with a CPU-time limit of LIMIT s (RLIMIT_CPU; wall cap
# 4*LIMIT); print rc, user+sys CPU of the child, wall.  rc=CPULIMIT if killed by the CPU limit.
import sys, subprocess, resource, time, signal
out, lim, cmd = sys.argv[1], float(sys.argv[2]), sys.argv[3:]
t0 = time.time()
def pre():
    resource.setrlimit(resource.RLIMIT_CPU, (int(lim), int(lim) + 5))
try:
    rc = subprocess.run(cmd, stdout=open(out, 'w'), stderr=subprocess.STDOUT, timeout=4 * lim, preexec_fn=pre).returncode
    if rc in (-signal.SIGXCPU, -signal.SIGKILL): rc = 'CPULIMIT'
except subprocess.TimeoutExpired:
    rc = 'WALLTIMEOUT'
r = resource.getrusage(resource.RUSAGE_CHILDREN)
print(f'rc={rc} cpu={r.ru_utime + r.ru_stime:.1f} wall={time.time() - t0:.1f}')
