import subprocess, os
D = os.path.dirname(os.path.abspath(__file__))
def tomv_input(p, col, spec, norm):
    out = [f"{p} {sum(col)} {norm}", " ".join(map(str, col))]
    for m in range(p):
        out.append(str(len(spec[m])))
        for v in spec[m]: out.append(" ".join(map(str, v)))
    return "\n".join(out) + "\n"
def tomv(p, col, spec, norm, args=()):
    r = subprocess.run([os.path.join(D, "tomv"), *map(str, args)], input=tomv_input(p, col, spec, norm),
                       capture_output=True, text=True, check=True)
    sols = set()
    for l in r.stdout.splitlines():
        if l.startswith("SOL"): sols.add(frozenset(tuple(map(int, t.split(","))) for t in l.split()[1:]))
    done = [l for l in r.stdout.splitlines() if l.startswith("DONE")]
    assert len(done) == 1, r.stdout
    return sols, done[0]
