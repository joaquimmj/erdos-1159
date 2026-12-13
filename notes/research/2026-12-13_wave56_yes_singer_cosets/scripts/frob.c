// frob: unions of j orbits of the affine Frobenius A_s(x) = p x + s on Z_m (m | N = p^2+p+1), Singer coset model.
// usage: frob p m s jmax Ccap mulo muhi
//   A_s has order 3 on Z_m (p^3 = 1 and 1+p+p^2 = 0 mod m). For s = 0 these are the singer:d:1 orbits; when
//   p = 1 mod 3 and 3 | m, s = 1, 2 are not conjugate to s = 0 by any translation (s mod 3 is invariant), and the
//   corresponding point sets are invariant under a fixed-point-free order-3 element g^s.phi of the Singer normaliser.
//   Enumerates all unions of j <= jmax orbits with mean load |T|(p+1)/m in [mulo, muhi]; prints per j the cumulative
//   counts of blocking unions with max load <= C (C = 1..Ccap) and one best union.
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
static int find_prim(ll p, ll N, ll *A, ll *B, ll *Cc){
  for(ll a=1;a<p;a++){
   if(p%3==1){ ll r=1,e=(p-1)/3,bb=a; while(e){ if(e&1) r=r*bb%p; bb=bb*bb%p; e>>=1;} if(r==1) continue; }
   for(ll b=0;b<p;b++) for(ll c=0;c<p;c++){
    ll u0=1,u1=0,u2=0; ll i;
    for(i=1;i<=N;i++){ ll t=u2; ll n0=(t*a)%p,n1=(u0+t*b)%p,n2=(u1+t*c)%p; u0=n0;u1=n1;u2=n2; if(u1==0&&u2==0) break; }
    if(i==N){*A=a;*B=b;*Cc=c;return 1;} }}
  return 0;
}
int main(int argc,char**argv){
  ll p=atoll(argv[1]), m=atoll(argv[2]), s=atoll(argv[3]); int jmax=atoi(argv[4]), Ccap=atoi(argv[5]);
  double mulo=atof(argv[6]), muhi=atof(argv[7]);
  ll N=p*p+p+1; if(N%m) return 1;
  ll a,b,c; if(!find_prim(p,N,&a,&b,&c)) return 1;
  int *L=calloc(2*m,sizeof(int)); ll u0=1,u1=0,u2=0;
  for(ll i=0;i<N;i++){ if(u2==0) L[i%m]++; ll t=u2; ll n0=(t*a)%p,n1=(u0+t*b)%p,n2=(u1+t*c)%p; u0=n0;u1=n1;u2=n2; }
  // orbits of A_s
  int *seen=calloc(m,sizeof(int)); ll *orb=malloc(3*m*sizeof(ll)); int *osz=malloc(m*sizeof(int)); ll no=0;
  for(ll x=0;x<m;x++) if(!seen[x]){ ll y=x; int n=0; do{ seen[y]=1; orb[3*no+n++]=y; y=( (p%m)*y + s)%m; }while(y!=x && n<3);
    if(y!=x){fprintf(stderr,"orbit error\n");return 1;} osz[no++]=n; }
  // load contribution of orbit o at line class r: W[o][r] = sum_{x in orbit} L(x - r)
  int *W=malloc((size_t)no*m*sizeof(int));
  for(ll o=0;o<no;o++) for(ll r=0;r<m;r++){ int v=0; for(int i=0;i<osz[o];i++) v+=L[((orb[3*o+i]-r)%m+m)%m]; W[o*m+r]=v; }
  printf("p %lld m %lld s %lld orbits %lld poly %lld %lld %lld\n",p,m,s,no,a,b,c);
  int *acc=malloc(m*sizeof(int)), *acc2=malloc(m*sizeof(int));
  for(int j=1;j<=jmax && j<=3;j++){
    ll *hist=calloc(Ccap+2,sizeof(ll)); int best=Ccap+1; ll bo[3]={-1,-1,-1};
    ll o1,o2,o3;
    for(o1=0;o1<no;o1++){
      for(ll r=0;r<m;r++) acc[r]=W[o1*m+r];
      if(j==1){ int sz=osz[o1]; double mu=sz*(p+1.0)/m; if(mu<mulo||mu>muhi) continue;
        int mx=0,bad=0; for(ll r=0;r<m;r++){int v=acc[r]; if(v==0||v>Ccap){bad=1;break;} if(v>mx)mx=v;}
        if(!bad){hist[mx]++; if(mx<best){best=mx;bo[0]=o1;}} continue; }
      for(o2=o1+1;o2<no;o2++){
        int sz2=osz[o1]+osz[o2];
        if(j==2){ double mu=sz2*(p+1.0)/m; if(mu<mulo||mu>muhi) continue;
          int mx=0,bad=0; for(ll r=0;r<m;r++){int v=acc[r]+W[o2*m+r]; if(v==0||v>Ccap){bad=1;break;} if(v>mx)mx=v;}
          if(!bad){hist[mx]++; if(mx<best){best=mx;bo[0]=o1;bo[1]=o2;}} continue; }
        int bad=0; for(ll r=0;r<m;r++){int v=acc[r]+W[o2*m+r]; if(v>Ccap){bad=1;break;} acc2[r]=v;} if(bad) continue;
        for(o3=o2+1;o3<no;o3++){
          double mu=(sz2+osz[o3])*(p+1.0)/m; if(mu<mulo||mu>muhi) continue;
          int mx=0,bad3=0; for(ll r=0;r<m;r++){int v=acc2[r]+W[o3*m+r]; if(v==0||v>Ccap){bad3=1;break;} if(v>mx)mx=v;}
          if(!bad3){hist[mx]++; if(mx<best){best=mx;bo[0]=o1;bo[1]=o2;bo[2]=o3;}}
        }
      }
    }
    ll cum=0; printf("j %d cum",j); for(int C=1;C<=Ccap;C++){cum+=hist[C]; printf(" %lld",cum);}
    if(best<=Ccap){ printf(" best %d reps",best); for(int i=0;i<j;i++) printf(" %lld",orb[3*bo[i]]); }
    else printf(" best none");
    printf("\n"); fflush(stdout); free(hist);
  }
  return 0;
}
