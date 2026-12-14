import sys, random, re; sys.path.insert(0,'.')
from indep import *
from run1 import summ
R='../../../../'
W3='notes/research/2026-12-10_wave3_sporadic_bohr/W3-sporadic/coords/'
fs=[W3+f for f in ['hesse_p7_C4.txt','hesse_p7_C5.txt','A5_p11_C5.txt','icosa31_p11.txt','icosa_p11_C5.txt','hesse_p13_C5.txt','p17_C5_s33.txt','p17_C5_s34.txt','p17_C5_s35.txt','A5_p19_C5.txt','icosa_p19_C5.txt','hesse_sub_p19_C5.txt','hesse_p19_C8.txt','octa_p23_C5.txt']]
fs+=['notes/research/2026-12-10_wave4_upper_sweep/W4-upper-sweep/wit/p31_K5_octa.txt','notes/research/2026-12-10_wave4_upper_sweep/W4-upper-sweep/wit/p37_K5_singer_7_1.txt']
fs+=[W3+f for f in ['icosa_p31_C7.txt','hesse_p31_C8.txt','klein_p29_C7.txt','icosa_p29_C7.txt']]
for f in fs:
    q=int(re.search(r'p(\d+)',f.split('/')[-1]).group(1))
    Fd=F(q)
    try: summ(f.split('/')[-1],Fd,readset(R+f,Fd),nullrng=random.Random(3))
    except Exception as ex: print(f,'ERR',ex,flush=True)
