// usage: dset p a b c  -> prints N and the Singer difference set D = {i in [0,N): coeff of x^2 in x^i == 0}
// GF(p^3) = F_p[x]/(x^3 - c x^2 - b x - a)
#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){long p=atol(argv[1]),a=atol(argv[2]),b=atol(argv[3]),c=atol(argv[4]);
long N=p*p+p+1; long u0=1,u1=0,u2=0; long cnt=0;
printf("%ld\n",N);
for(long i=0;i<N;i++){ if(u2==0){printf("%ld\n",i);cnt++;}
  if(i>0 && u1==0 && u2==0){fprintf(stderr,"scalar at %ld\n",i);return 1;}
  // multiply by x: (u0 + u1 x + u2 x^2) x = u2 x^3 + u0 x + u1 x^2 ; x^3 = a + b x + c x^2
  long t=u2; long n0=(t*a)%p, n1=(u0+t*b)%p, n2=(u1+t*c)%p; u0=n0;u1=n1;u2=n2;}
if(cnt!=p+1){fprintf(stderr,"bad count %ld\n",cnt);return 1;}
return 0;}
