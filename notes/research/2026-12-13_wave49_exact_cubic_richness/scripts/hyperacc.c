/* hyperacc: given n linear conditions c_i in F_p^d with weights w_i, find the projective
   points y in P^{d-1} maximising sum_{i: c_i . y = 0} w_i  (a curve in a d-dim linear system
   with coordinates y contains the S-orbit i iff c_i . y = 0).
   mode 0 (exact): accumulate every hyperplane c_i^perp in an array over P^{d-1}.
   mode 1 (random nets): T trials; choose j = d-3 random nonzero conditions of full rank,
   restrict to the net (P^2) of curves through them, accumulate lines there (exact inside the net).
   Output: top N distinct curves (count, coefficient vector).
   Input (stdin): p d n mode T seed N, then n lines "w c_0 .. c_{d-1}". */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef long long ll;
static int p, d, n, mode, N; static ll T; static unsigned long long rs;
static int *inv;
static unsigned long long rnd(void){ rs ^= rs<<13; rs ^= rs>>7; rs ^= rs<<17; return rs; }
static int md(ll a){ a%=p; if(a<0)a+=p; return (int)a; }
/* index of normalised (first nonzero = 1) vector of length k; tables offk[k][i] */
static ll PW[20]; static ll OFF[17][17];
static void mktab(void){ PW[0]=1; for(int i=1;i<20;i++) PW[i]=PW[i-1]*p;
  for(int k=1;k<=16;k++){ ll t=0; for(int i=0;i<k;i++){ OFF[k][i]=t; t+=PW[k-1-i]; } } }
static ll pidx(int *v, int k){
  int i=0; while(i<k && v[i]==0) i++;
  if(i==k) return -1;
  int s=inv[v[i]]; ll id=0;
  if(s==1){ for(int j=i+1;j<k;j++) id = id*p + v[j]; }
  else for(int j=i+1;j<k;j++) id = id*p + (ll)v[j]*s%p;
  return OFF[k][i]+id;
}
static void unidx(ll id, int k, int *v){
  int i; for(i=0;i<k;i++){ if(i==k-1 || id < OFF[k][i+1]) break; }
  id-=OFF[k][i];
  for(int j=0;j<k;j++) v[j]=0; v[i]=1;
  for(int j=k-1;j>i;j--){ v[j]=(int)(id%p); id/=p; }
}
static ll npts(int k){ ll a=0,b=1; for(int i=0;i<k;i++){ a+=b; b*=p; } return a; }
/* add weight w to every point of hyperplane {y : c.y = 0} in P^{k-1} */
static void addhyp(int *c, int k, int w, int *acc){
  int piv=-1; for(int i=0;i<k;i++) if(c[i]){ piv=i; break; }
  int y[16], fr[16]; int nf=0; for(int i=0;i<k;i++) if(i!=piv) fr[nf++]=i;
  int ip=inv[c[piv]];
  /* enumerate free coords as projective points of P^{k-2}, plus nothing else (free part zero => y=0) */
  ll M=npts(k-1); int z[16];
  for(ll t=0;t<M;t++){
    unidx(t,k-1,z);
    ll s=0; for(int a=0;a<nf;a++){ y[fr[a]]=z[a]; s+= (ll)c[fr[a]]*z[a]; }
    y[piv]=md(-(s%p)*ip);
    acc[pidx(y,k)]+=w;
  }
}
/* fast path: line c in P^2, normalisation first-nonzero = 1, index (1,a,b)->a p + b, (0,1,b)->p^2+b, (0,0,1)->p^2+p */
static void addline(int *c, int w, int *acc){
  ll pp=(ll)p*p;
  int c0=c[0],c1=c[1],c2=c[2];
  if(c2){ int ic=inv[c2];
    for(int a=0;a<p;a++){ int z=md(-(ll)(c0+(ll)c1*a)%p*ic); acc[(ll)a*p+z]+=w; }
    acc[pp+md(-(ll)c1*ic)]+=w; }
  else if(c1){ int ic=inv[c1]; /* c0 x + c1 y = 0 : y = -c0/c1 x */
    int yv=md(-(ll)c0*ic); for(int b=0;b<p;b++) acc[(ll)yv*p+b]+=w; acc[pp+p]+=w; }
  else { /* x = 0 */ for(int b=0;b<p;b++) acc[pp+b]+=w; acc[pp+p]+=w; }
}
/* nullspace of j x d matrix A (rows) mod p; returns dim and basis in K (dim x d) */
static int nullsp(int A[][16], int j, int dd, int K[][16]){
  int B[16][16]; for(int r=0;r<j;r++) for(int c=0;c<dd;c++) B[r][c]=A[r][c];
  int pc[16], rk=0; int isp[16]; memset(isp,0,sizeof isp);
  for(int c=0;c<dd && rk<j;c++){
    int r0=-1; for(int r=rk;r<j;r++) if(B[r][c]){ r0=r; break; }
    if(r0<0) continue;
    for(int c2=0;c2<dd;c2++){ int t=B[rk][c2]; B[rk][c2]=B[r0][c2]; B[r0][c2]=t; }
    int s=inv[B[rk][c]]; for(int c2=0;c2<dd;c2++) B[rk][c2]=(int)((ll)B[rk][c2]*s%p);
    for(int r=0;r<j;r++) if(r!=rk && B[r][c]){ int f=B[r][c]; for(int c2=0;c2<dd;c2++) B[r][c2]=md(B[r][c2]-(ll)f*B[rk][c2]); }
    pc[rk]=c; isp[c]=1; rk++;
  }
  int nd=0;
  for(int c=0;c<dd;c++) if(!isp[c]){
    for(int c2=0;c2<dd;c2++) K[nd][c2]=0; K[nd][c]=1;
    for(int r=0;r<rk;r++) K[nd][pc[r]]=md(-B[r][c]);
    nd++;
  }
  return nd;
}
static int *W; static int (*C)[16];
static int LC=0, DEG, NM, EXP[64][3], Bm[16][64], NS; static int (*SP)[3]; static int *EM; /* EM[i*NM+m] */
static int powtab[64][3][8];
static int evalF(int *coef, int *x){ ll s=0; for(int m=0;m<NM;m++){ if(!coef[m]) continue; ll t=coef[m];
  for(int v=0;v<3;v++){ for(int e=0;e<EXP[m][v];e++) t=t*x[v]%p; } s+=t; } return (int)(s%p); }
static int mstar(int *y, int dd, int *rawout){
  int coef[64]; for(int m=0;m<NM;m++){ ll s=0; for(int r=0;r<dd;r++) s+=(ll)y[r]*Bm[r][m]; coef[m]=(int)(s%p); }
  static int X[4096]; int nx=0;
  for(int i=0;i<NS;i++){ ll s=0; int *e=EM+(ll)i*NM; for(int m=0;m<NM;m++) if(coef[m]) s+=(ll)coef[m]*e[m]; if(s%p==0) X[nx++]=i; }
  *rawout=nx;
  static int comp[64][3]; int nc=0;
  for(int a=0;a<nx;a++) for(int b=a+1;b<nx;b++){
    int *u=SP[X[a]], *v=SP[X[b]];
    int l[3]={md((ll)u[1]*v[2]-(ll)u[2]*v[1]), md((ll)u[2]*v[0]-(ll)u[0]*v[2]), md((ll)u[0]*v[1]-(ll)u[1]*v[0])};
    int known=0; for(int c=0;c<nc;c++){ /* same line? cross product zero */
      if(md((ll)l[0]*comp[c][1]-(ll)l[1]*comp[c][0])==0 && md((ll)l[1]*comp[c][2]-(ll)l[2]*comp[c][1])==0 && md((ll)l[0]*comp[c][2]-(ll)l[2]*comp[c][0])==0){known=1;break;} }
    if(known) continue;
    int ok=1; for(int t=1;t<DEG && ok;t++){ int x[3]; for(int q=0;q<3;q++) x[q]=(int)((u[q]+(ll)t*v[q])%p); if(evalF(coef,x)) ok=0; }
    if(ok && nc<64){ comp[nc][0]=l[0]; comp[nc][1]=l[1]; comp[nc][2]=l[2]; nc++; }
  }
  if(!nc) return nx;
  int m=0; for(int a=0;a<nx;a++){ int *u=SP[X[a]]; int on=0; for(int c=0;c<nc;c++) if(((ll)u[0]*comp[c][0]+(ll)u[1]*comp[c][1]+(ll)u[2]*comp[c][2])%p==0){on=1;break;} if(!on) m++; }
  return m;
}
static ll nout=0; static ll skipnets=0; static int bestm=0;
static int thr(void){ int t=bestm-2; return t>N? t: N; } static const ll MAXOUT=400000; static int trunc=0;
#define HB 22
static unsigned long long *HK=0; static ll hused=0;
static int seen_before(int *v, int k){ /* normalised v; returns 1 if already examined */
  if(!HK){ HK=calloc((size_t)1<<HB, sizeof(unsigned long long)); }
  int u[16]; memcpy(u,v,sizeof(int)*k); int i=0; while(i<k&&!u[i]) i++; if(i<k){ int s=inv[u[i]]; for(int j=0;j<k;j++) u[j]=(int)((ll)u[j]*s%p); }
  unsigned long long h=1469598103934665603ULL; for(int j=0;j<k;j++){ h^=(unsigned long long)u[j]+1; h*=1099511628211ULL; h^=h>>29; }
  if(h==0) h=1;
  if(hused > ((ll)1<<HB)*3/4) return 0;
  size_t m=((size_t)1<<HB)-1, pos=h&m;
  while(HK[pos]){ if(HK[pos]==h) return 1; pos=(pos+1)&m; }
  HK[pos]=h; hused++; return 0;
}
static void emit(int cnt, int *v, int k){
  if(LC && seen_before(v,k)) return;
  if(nout>=MAXOUT){ trunc=1; return; }
  if(LC){ int raw; int m=mstar(v,k,&raw); if(m<thr()) return; if(m>bestm) bestm=m; printf("%d %d",m,raw); }
  else printf("%d",cnt); for(int j=0;j<k;j++) printf(" %d",v[j]); printf("\n"); nout++;
}
int main(void){
  if(scanf("%d %d %d %d %lld %llu %d",&p,&d,&n,&mode,&T,&rs,&N)!=7) return 1;
  if(rs==0) rs=88172645463325252ULL;
  inv=malloc(sizeof(int)*p); inv[0]=0; for(int a=1;a<p;a++){ ll r=1,b=a,e=p-2; while(e){ if(e&1) r=r*b%p; b=b*b%p; e>>=1; } inv[a]=(int)r; }
  mktab();
  W=malloc(sizeof(int)*n); C=malloc(sizeof(int[16])*n);
  int base=0; int *nz=malloc(sizeof(int)*n); int nn=0;
  for(int i=0;i<n;i++){ if(scanf("%d",&W[i])!=1) return 2; int z=1; for(int j=0;j<d;j++){ int x; if(scanf("%d",&x)!=1) return 2; C[i][j]=md(x); if(C[i][j]) z=0; } if(z) base+=W[i]; else nz[nn++]=i; }
  if(scanf("%d",&LC)==1 && LC){
    if(scanf("%d %d",&DEG,&NM)!=2) return 3;
    for(int m=0;m<NM;m++) for(int v=0;v<3;v++) if(scanf("%d",&EXP[m][v])!=1) return 3;
    for(int r=0;r<d;r++) for(int m=0;m<NM;m++){ int x; if(scanf("%d",&x)!=1) return 3; Bm[r][m]=md(x); }
    if(scanf("%d",&NS)!=1) return 3; SP=malloc(sizeof(int[3])*NS); EM=malloc(sizeof(int)*NS*NM);
    for(int i=0;i<NS;i++){ for(int v=0;v<3;v++){ int x; if(scanf("%d",&x)!=1) return 3; SP[i][v]=md(x);} }
    for(int i=0;i<NS;i++) for(int m=0;m<NM;m++){ ll t=1; for(int v=0;v<3;v++) for(int e=0;e<EXP[m][v];e++) t=t*SP[i][v]%p; EM[(ll)i*NM+m]=(int)t; }
  } else LC=0;
  if(mode==0){
    ll M=npts(d); int *acc=calloc(M,sizeof(int));
    for(int a=0;a<nn;a++) addhyp(C[nz[a]],d,W[nz[a]],acc);
    int v[16];
    for(ll t=0;t<M;t++){ if(acc[t]+base>=thr()){ unidx(t,d,v); emit(acc[t]+base,v,d);} }
    free(acc);
  } else {
    int j=d-3; if(nn<j+3){ printf("# good 0\n# base %d\n# nz %d\n# trunc 0\n# skipped 1\n",base,nn); return 0; }
    ll M=npts(3); int *acc=malloc(sizeof(int)*M); int A[16][16], K[16][16];
    ll good=0;
    for(ll tr=0;tr<T;tr++){
      int pick[16];
      for(int a=0;a<j;a++){ again: pick[a]=nz[rnd()%nn]; for(int b=0;b<a;b++) if(pick[b]==pick[a]) goto again; }
      for(int a=0;a<j;a++) for(int c=0;c<d;c++) A[a][c]=C[pick[a]][c];
      if(nullsp(A,j,d,K)!=3) continue;
      good++;
      memset(acc,0,sizeof(int)*M); int b2=base;
      for(int a=0;a<nn;a++){
        int *c=C[nz[a]]; int u[3];
        for(int r=0;r<3;r++){ ll s=0; for(int q=0;q<d;q++) s+=(ll)c[q]*K[r][q]; u[r]=md(s); }
        if(!u[0]&&!u[1]&&!u[2]) b2+=W[nz[a]]; else addline(u,W[nz[a]],acc);
      }
      /* all members of this net share > DEG^2 points of S => common component (Bezout); every member
         is reducible, so the net is skipped (it cannot contain an absolutely irreducible rich curve) */
      if(LC && b2 > DEG*DEG){ skipnets++; continue; }
      int y[3], v[16];
      for(ll t=0;t<M;t++) if(acc[t]+b2>=thr()){ unidx(t,3,y); for(int q=0;q<d;q++){ ll s=0; for(int r=0;r<3;r++) s+=(ll)y[r]*K[r][q]; v[q]=md(s);} emit(acc[t]+b2,v,d); }
    }
    fprintf(stderr,"good_trials %lld\n",good);
    printf("# good %lld\n# skipnets %lld\n",good,skipnets);
  }
  printf("# base %d\n# nz %d\n# trunc %d\n",base,nn,trunc);
  return 0;
}
