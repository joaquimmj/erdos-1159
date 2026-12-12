import glob, json, ast, re
from flag import Flag, tvec
exec(open('pc.py').read())
for fn in sorted(glob.glob('wit_q*.json')+glob.glob('qwit_q*.json')):
    q,s,t3=map(int,re.findall(r'q(\d+)_s(\d+)_t(\d+)',fn)[0])
    W={ast.literal_eval(k):v for k,v in json.load(open(fn)).items()}
    W={k:v for k,v in W.items() if k[0] in 'xzwu'}
    F=Flag(q,s,tvec(q,s,t3))
    print(fn,'linear viol',len(F.check(W)),'pair viol',pairs_check(F,W))
