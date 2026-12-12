// print Singer difference set D for prime p: indices i in [0,N) with c2(x^i)=0
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
int main(int argc,char**argv){
  ll p=atoll(argv[1]); ll N=p*p+p+1;
  // factor N
  ll primes[64];int np=0; ll n=N;
  for(ll d=2;d*d<=n;d++) if(n%d==0){primes[np++]=d; while(n%d==0)n/=d;}
  if(n>1)primes[np++]=n;
  for(ll f0=1;f0<p;f0++)for(ll f1=0;f1<p;f1++)for(ll f2=0;f2<p;f2++){
    int root=0; for(ll r=0;r<p;r++){ if(((r*r%p*r - f2*r%p*r - f1*r - f0)%p+3*p)%p==0){root=1;break;}}
    if(root)continue;
    ll c0=1,c1=0,c2=0; ll cnt=0; 
    // store c2==0 indices and check x^{N/q}
    ll *Dv=malloc(sizeof(ll)*(p+2)); int nd=0; int ok=1;
    for(ll i=0;i<N;i++){
      if(c2==0){ if(nd<p+1) Dv[nd]=i; nd++; }
      for(int j=0;j<np;j++) if(i==N/primes[j] && c1==0 && c2==0) ok=0;
      ll t0=(c2*f0)%p, t1=(c0+c2*f1)%p, t2=(c1+c2*f2)%p; c0=t0;c1=t1;c2=t2;
    }
    if(!(c1==0&&c2==0)) ok=0;
    if(ok && nd==p+1){ printf("%lld %lld\n",p,N); for(int j=0;j<nd;j++) printf("%lld\n",Dv[j]); return 0;}
    free(Dv);
  }
  return 1;
}
