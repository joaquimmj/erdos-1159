"""Locations of the external tools and small run helpers.
Set W45_BIN (directory holding cadical, drat-trim, lrat-check, roundingsat, veripb) and W45_WORK
(scratch directory for CNF/OPB files and proofs) in the environment."""
import os
import subprocess
import time
import hashlib

BIN = os.environ.get("W45_BIN", "bin")
WORK = os.environ.get("W45_WORK", "work")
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


def status(out):
    for line in out.splitlines():
        if line.startswith("s "):
            return line[2:].strip()
    return "TIMEOUT" if "TIMEOUT" in out else "?"
