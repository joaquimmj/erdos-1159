"""Tool paths and helpers. Set W51_BIN (directory holding roundingsat, veripb, cadical, drat-trim) and W51_WORK
(scratch directory for OPB files and proofs, OUTSIDE the repository)."""
import os
import subprocess
import time
import hashlib

BIN = os.environ.get("W51_BIN", "bin")
WORK = os.environ.get("W51_WORK", "work")
os.makedirs(WORK, exist_ok=True)


def tool(name):
    return os.path.join(BIN, name)


def run(cmd, timeout=None):
    t = time.time()
    try:
        r = subprocess.run(["nice", "-n", "19"] + cmd, capture_output=True, text=True, timeout=timeout)
        out = r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        out = "TIMEOUT"
    return out, time.time() - t


def sha(fn, n=16):
    h = hashlib.sha256()
    with open(fn, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()[:n]
