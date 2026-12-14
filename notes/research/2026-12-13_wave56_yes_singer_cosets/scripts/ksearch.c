// ksearch: exhaustive search over unions of k cosets of a Singer subgroup of PG(2,p), p prime.
// usage: ksearch p m k Ccap [shuffle_seed]
//   builds GF(p^3) = F_p[x]/(x^3 - c x^2 - b x - a) with the first primitive (a,b,c) in lexicographic order
//   (a = 1.., b, c), the Singer difference set D = {i in Z_N : x^2-coefficient of x^i is 0}, N = p^2+p+1,
//   L(r) = #{i in D : i = r mod m} (m | N), and enumerates every T = {0 < t_1 < ... < t_{k-1}} subset Z_m with 0 in T.
//   Load of line j on S = union of cosets T + mZ_N is sum_{t in T} L(t - j mod m) (it depends only on j mod m).
//   Output: histogram of max load over blocking T (all loads >= 1) with max load <= Ccap, counted over T containing 0.
//   shuffle_seed > 0: L is replaced by a uniformly random permutation of its values (control with the same histogram).
// Lines printed: "L_hist v:count ...", "count C n" for C <= Ccap, "best C T..." (first T achieving the minimum).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
static ll P;
static int find_prim(ll p, ll N, ll *A, ll *B, ll *Cc){
  for(ll a=1;a<p;a++){
   if(p%3==1){ ll r=1,e=(p-1)/3,bb=a; while(e){ if(e&1) r=r*bb%p; bb=bb*bb%p; e>>=1;} if(r==1) continue; }
   for(ll b=0;b<p;b++) for(ll c=0;c<p;c++){
    ll u0=1,u1=0,u2=0; ll i;
    for(i=1;i<=N;i++){ ll t=u2; ll n0=(t*a)%p,n1=(u0+t*b)%p,n2=(u1+t*c)%p; u0=n0;u1=n1;u2=n2;
      if(u1==0&&u2==0) break; }
    if(i==N){*A=a;*B=b;*Cc=c;return 1;}
  }}
  return 0;
}
static unsigned long long rs=88172645463325252ULL;
static unsigned long long xr(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
int main(int argc,char**argv){
  if(argc<5){fprintf(stderr,"usage\n");return 1;}
  ll p=atoll(argv[1]), m=atoll(argv[2]); int k=atoi(argv[3]); int Ccap=atoi(argv[4]);
  ll S = argc>5? atoll(argv[5]) : 0; ll seed=0;
  ll N=p*p+p+1; if(N%m){fprintf(stderr,"m must divide N\n");return 1;}
  ll a,b,c; if(!find_prim(p,N,&a,&b,&c)){fprintf(stderr,"no primitive\n");return 1;}
  int *L=calloc(2*m+2,sizeof(int)); ll u0=1,u1=0,u2=0, cnt=0;
  for(ll i=0;i<N;i++){ if(u2==0){L[i%m]++;cnt++;} ll t=u2; ll n0=(t*a)%p,n1=(u0+t*b)%p,n2=(u1+t*c)%p; u0=n0;u1=n1;u2=n2; }
  if(cnt!=p+1){fprintf(stderr,"bad line size\n");return 1;}
  int *L0=malloc(m*sizeof(int)); for(ll i=0;i<m;i++) L0[i]=L[i];
  for(seed=0; seed<=S; seed++){
  for(ll i=0;i<m;i++) L[i]=L0[i];
  if(seed>0){ rs = 88172645463325252ULL ^ ((unsigned long long)seed*0x9E3779B97F4A7C15ULL); for(int r=0;r<20;r++) xr();
    for(ll i=m-1;i>0;i--){ ll j=xr()%(i+1); int t=L[i];L[i]=L[j];L[j]=t; } }
  if(0){ rs ^= (unsigned long long)seed*0x9E3779B97F4A7C15ULL; for(int r=0;r<20;r++) xr();
    for(ll i=m-1;i>0;i--){ ll j=xr()%(i+1); int t=L[i];L[i]=L[j];L[j]=t; } }
  for(ll i=0;i<m;i++) L[i+m]=L[i];
  int maxv=0; for(ll i=0;i<m;i++) if(L[i]>maxv) maxv=L[i];
  if(seed==0){ printf("p %lld m %lld k %d poly %lld %lld %lld\nL_hist",p,m,k,a,b,c);
  for(int v=0;v<=maxv;v++){ ll n=0; for(ll i=0;i<m;i++) n+=(L[i]==v); printf(" %d:%lld",v,n);} printf("\n"); }
  ll *hist=calloc(Ccap+2,sizeof(ll)); int best=Ccap+1; ll bestT[8]={0};
  ll t[8]; t[0]=0;
  // iterative enumeration of t[1]<...<t[k-1] in [1,m-1]
  int *acc=calloc((size_t)m*(k+1),sizeof(int)); // acc[j*m + r] = sum_{i<j} L(t_i + r)
  for(ll r=0;r<m;r++) acc[1*m+r]=L[r];
  if(k==1){ int mx=0,ok=1; for(ll r=0;r<m;r++){int v=L[r]; if(v==0||v>Ccap){ok=0;break;} if(v>mx)mx=v;}
    if(ok){hist[mx]++; best=mx;} }
  else {
    int j=1; t[1]=0;
    while(j>=1){
      t[j]++;
      if(t[j] > m-(k-j)){ j--; continue; }
      // partial sums: acc[j+1] = acc[j] + L(t_j + r); prune if any partial sum > Ccap (loads only grow)
      int *src=acc+(size_t)j*m, *dst=acc+(size_t)(j+1)*m; int *Lt=L+t[j]; int bad=0;
      if(j<k-1){ for(ll r=0;r<m;r++){ int v=src[r]+Lt[r]; if(v>Ccap){bad=1;break;} dst[r]=v; }
        if(bad) continue; j++; t[j]=t[j-1]; continue; }
      int mx=0;
      for(ll r=0;r<m;r++){ int v=src[r]+Lt[r]; if(v==0||v>Ccap){bad=1;break;} if(v>mx)mx=v; }
      if(bad) continue;
      hist[mx]++; if(mx<best){best=mx; for(int i=0;i<k;i++) bestT[i]=t[i];}
    }
  }
  ll cum=0; printf("seed %lld cum",seed); for(int C=1;C<=Ccap;C++){ cum+=hist[C]; printf(" %lld",cum);}
  if(best<=Ccap){ printf(" best %d T",best); for(int i=0;i<k;i++) printf(" %lld",bestT[i]); }
  else printf(" best none");
  printf("\n"); fflush(stdout);
  free(hist); free(acc);
  }
  return 0;
}
