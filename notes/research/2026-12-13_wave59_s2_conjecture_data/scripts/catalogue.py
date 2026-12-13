#!/usr/bin/env python3
"""catalogue.py — classify the group labels in stored prime witness file names (repo-wide) against
the S2-AI window: torus H_{s,t}^{(e)} with j0(C) <= t <= C and t^j e^(j-1) <= p^(1/2) (j = j0(C)),
and a relaxed window (t <= C, |H| >= p^(5/6)).  Labels are taken from file names only; where the label
does not name the group (sweep files pK_C), the class is 'see W25 stabilisers'."""
import glob, os, re, collections
J0 = {4: 4, 5: 4, 6: 4, 7: 4, 8: 6, 9: 6, 10: 6, 11: 6, 12: 8, 13: 8, 14: 8}
files = sorted(set(glob.glob("../*/witnesses/p*.txt") + glob.glob("../*/out/witnesses/p*.txt") +
                   glob.glob("../../../results/lsinv/run_*/p*_K*.txt")))
rows, cnt = [], collections.Counter()
for f in files:
    b = os.path.basename(f)[:-4]
    m = re.match(r"p(\d+)_K(\d+)_?(.*)", b)
    if not m: continue
    p, C, lab = int(m.group(1)), int(m.group(2)), m.group(3)
    j = J0.get(C, C + 1)
    if lab.startswith("kr_"):
        t = int(lab.split("_")[1]); e = 1; cls = "torus K_r=H_{1,%d}, e=1" % t
        strict = (j <= t <= C) and t ** j * e ** (j - 1) <= p ** 0.5
        relaxed = t <= C
        where = "wide (t>C)" if t > C else ("narrow t<j0: AGY class (bounded degree, bounded index)" if t < j else "in [j0,C]")
    elif lab.startswith("krmu"):
        # krmu_m4_r: K_r = H_{1,r} (e = 1) extended by mu_4 (W25 "mu4 recipe"); the torus part has e = 1
        mm_ = re.match(r"krmu_m(\d+)_r(\d+)", lab); t = int(mm_.group(2)); e = 1
        strict = (j <= t <= C) and t ** j * e ** (j - 1) <= p ** 0.5; relaxed = t <= C
        where = "wide (t>C)" if t > C else ("narrow t<j0: AGY class" if t < j else "t in [j0,C], e=1: relaxed window")
        cls = "torus K_r=H_{1,%d} + mu_%s (label krmu)" % (t, mm_.group(1))
    elif lab.startswith("torus") or lab.startswith("toruscyc"):
        k = int(lab.split("_")[1]); strict = relaxed = False
        where = "small torus subgroup, |H| ~ %d (index ~ p/%d)" % (k, k); cls = "torus small"
    elif lab.startswith("singer"):
        d = int(lab.split("_")[1]); strict = relaxed = False
        where = "Singer subgroup order %d (d/p = %.2f)" % (d, d / p); cls = "Singer"
    elif lab == "" or lab.startswith("G") or lab in ("octa",) or lab.startswith("gl2") or lab.startswith("mm") or lab.startswith("dg"):
        strict = relaxed = False; cls = "other/finite (" + (lab or "sweep: see W25 stabilisers") + ")"; where = "-"
    else:
        strict = relaxed = False; cls = "other (" + lab + ")"; where = "-"
    rows.append((p, C, b, cls, where, strict, relaxed))
    cnt[(cls.split(" (")[0] if cls.startswith("other") else cls.split(",")[0].split(" index")[0], strict, relaxed)] += 1
with open("out/witness_groups.txt", "w") as o:
    o.write("# p C file class detail strict_window relaxed_window\n")
    for r in rows: o.write("%d %d %s | %s | %s | %s | %s\n" % r)
    o.write("\n# counts (class, strict, relaxed)\n")
    for k, v in sorted(cnt.items(), key=lambda x: -x[1]): o.write("%s %d\n" % (k, v))
    o.write("\n# strict window is empty below p = %d for C <= 7 (t=4: 4^4 <= sqrt p) and below p = %.3g for 8 <= C <= 11 (6^6)\n"
            % (256 ** 2, (6 ** 6) ** 2))
print(open("out/witness_groups.txt").read()[-1500:])
