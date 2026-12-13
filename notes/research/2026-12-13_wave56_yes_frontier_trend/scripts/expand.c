// expand: print the points x^i (i in Z_N, i mod m in the given residue set) of PG(2,p), GF(p^3) = F_p[x]/(x^3-cx^2-bx-a)
// usage: expand p a b c m r1 r2 ...   -> lines "u0 u1 u2" (coefficients of 1, x, x^2)
#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){long p=atol(argv[1]),a=atol(argv[2]),b=atol(argv[3]),c=atol(argv[4]),m=atol(argv[5]);
 char *in=calloc(m,1); for(int k=6;k<argc;k++) in[atol(argv[k])%m]=1;
 long N=p*p+p+1,u0=1,u1=0,u2=0;
 for(long i=0;i<N;i++){ if(in[i%m]) printf("%ld %ld %ld\n",u0,u1,u2);
  long t=u2,n0=(t*a)%p,n1=(u0+t*b)%p,n2=(u1+t*c)%p; u0=n0;u1=n1;u2=n2;}
 return 0;}
