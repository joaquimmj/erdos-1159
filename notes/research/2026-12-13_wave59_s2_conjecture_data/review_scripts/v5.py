# F9 = F3[i], i^2=-1 ; elements (a,b)=a+bi
E=[(a,b) for a in range(3) for b in range(3)]
add=lambda u,v:((u[0]+v[0])%3,(u[1]+v[1])%3)
mul=lambda u,v:((u[0]*v[0]-u[1]*v[1])%3,(u[0]*v[1]+u[1]*v[0])%3)
neg=lambda u:((-u[0])%3,(-u[1])%3)
cube=lambda x:mul(mul(x,x),x)
three=(0,0) # "3" in their encoding unknown; any constant shifts g, irrelevant to bijectivity
for c in E:
  f=[cube(x) for x in E]; g=[add(add(neg(cube(x)),x),c) for x in E]
  if any(f[i]==g[i] for i in range(9)): continue
  def nb(h): return [m for m in E if len({add(h[i],neg(mul(m,E[i]))) for i in range(9)})==9]
  best=max(len(nb([ (f,g)[(s>>i)&1][i] for i in range(9)])) for s in range(512))
  print("c",c,"|D_f|",len(nb(f)),"|D_g|",len(nb(g)),"|Df∩Dg|",len(set(nb(f))&set(nb(g))),"max over splittings",best)
