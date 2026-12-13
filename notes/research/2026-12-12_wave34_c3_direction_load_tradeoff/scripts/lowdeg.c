/* Exhaustive: for prime p and degree d (2..6), all normalised f = x^d + a_{d-2} x^{d-2} + ... + a_2 x^2
   (every polynomial of degree d < p is affinely equivalent to one of these, and the number of bijective
   slopes m, i.e. f(x) - m x a permutation of F_p, is an affine invariant).  Reports the maximum number of
   bijective slopes, how many normalised f attain >= 2, and an example.  Usage: lowdeg p d */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc,char**argv){
  int p=atoi(argv[1]), d=atoi(argv[2]);
  int nfree = d-3; if(nfree<0) nfree=0;   /* coefficients a_2..a_{d-2} */
  long total=1; for(int i=0;i<nfree;i++) total*=p;
  static int pw[8][1024]; for(int x=0;x<p;x++){ long v=1; for(int e=0;e<8;e++){ pw[e][x]=(int)v; v=v*x%p; } }
  static int val[1024]; static unsigned char seen[1024];
  int best=0; long cnt2=0; int ex[8]={0}; int hist[64]={0};
  int a[8];
  for(long idx=0; idx<total; idx++){
    long t=idx; for(int i=0;i<nfree;i++){ a[i]=t%p; t/=p; }
    for(int x=0;x<p;x++){ long v=pw[d][x]; for(int i=0;i<nfree;i++) v+= (long)a[i]*pw[2+i][x]; val[x]=v%p; }
    int nb=0;
    for(int m=0;m<p;m++){
      memset(seen,0,p); int ok=1;
      for(int x=0;x<p;x++){ int b=((val[x]-m*x)%p+p)%p; if(seen[b]){ok=0;break;} seen[b]=1; }
      nb+=ok;
    }
    hist[nb<63?nb:63]++;
    if(nb>=2) cnt2++;
    if(nb>best){ best=nb; for(int i=0;i<nfree;i++) ex[i]=a[i]; }
  }
  printf("p=%d d=%d #f=%ld max_bij=%d #(bij>=2)=%ld hist:",p,d,total,best,cnt2);
  for(int i=0;i<64;i++) if(hist[i]) printf(" %d:%d",i,hist[i]);
  printf(" example a2..a%d=",d-2); for(int i=0;i<nfree;i++) printf("%d ",ex[i]); printf("\n");
  return 0;
}
