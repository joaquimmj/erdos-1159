"""ob(S) for the repo's prime witnesses; subsample points when n > NMAX.
usage: python3 run_primes.py LISTFILE > ../data/primes.txt"""
import sys, re, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hj import *
NMAX = int(os.environ.get("NMAX", "650"))
def prime_of(path):
    head = open(path).readline()
    m = re.search(r"PG\(2,(\d+)\)", head) or re.search(r"p=(\d+)", head)
    if m: return int(m.group(1))
    b = os.path.basename(path); m = re.search(r"p(\d+)_", b) or re.search(r"q(\d+)_", b)
    return int(m.group(1))
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
for rel in [l.strip() for l in open(sys.argv[1]) if l.strip() and not l.startswith("#")]:
    path = os.path.join(ROOT, rel)
    p = prime_of(path); F = GF(p)
    pts = sorted(set(read_points(path, p)))
    t = time.time()
    n = len(pts); sub = ""
    P0, _ = normalise(F, np.array(pts))
    caps = None
    if p <= 200:
        ll = line_loads(F, P0); caps = (int(np.flatnonzero(ll)[0]), len(ll) - 1)
    if n > NMAX:
        rng = random.Random(1); pts = rng.sample(pts, NMAX); sub = " sub=%d" % NMAX
    st = obstruction(F, pts)
    if caps is None:  # cap from rich lines of the subsample is only a lower bound; report full-set max via pairs if cheap
        caps = ("-", "-")
    print("p=%d n=%d%s loads=[%s..%s] rich=%d eqs=%d unk=%d ob_zero=%s rows_used=%d rank=%d hist=%s t=%.1fs  %s" % (
        p, n, sub, caps[0], caps[1], st["rich"], st["eqs"], st.get("unknowns_Fq", 0), st["ob_zero"], st["rows_used"], st["rank"],
        st["hist"], time.time() - t, rel), flush=True)
