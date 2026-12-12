from twoval2 import cantelli, scan
for C in [4,5,6,8]:
  for q in [7,11,13,17,23,29,31,37,43,61,97]:
    worst=None
    for s in range((3*q+3)//2, (C-1)*(q+1)+2):
        b=scan(q,s,lambda k,up: cantelli(q,s,k,up), range(1,C+1), q+3, 2*q)
        if worst is None or b[0]>worst[0]: worst=(b[0],s,b)
    print(C,q,worst,flush=True)
