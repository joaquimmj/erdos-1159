/* Simulated annealing on point sets of a projective plane given by incidence tables.
   stdin:  N k            (k = q+1)
           N*k ints        point -> lines
           mode seed iters T0 T1 ...
   mode 0 (cap):    C w size0        objective #skew + w*sum max(0,L-C), single flips; stops at 0
   mode 1 (moment): size nv  then nv vertex pairs (u_i v_i) of the target polygon (convex, ccw or degenerate)
                    objective = Euclidean distance of (u,v) = (S3/(N m1^3), S4/(N m1^4)) to the polygon,
                    S_j = sum_l (L_l)_j ; swap moves keep |S| fixed.
   stdout: final objective, then the point list. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

static int N, K;
static int *PL;
static int *L, *in;
static unsigned long long rs;
static double rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (rs >> 11) * (1.0/9007199254740992.0); }
static int rint_(int n){ return (int)(rnd()*n); }

static int nv; static double VU[64], VV[64];
static double segdist(double x,double y,double ax,double ay,double bx,double by){
  double dx=bx-ax, dy=by-ay, l2=dx*dx+dy*dy, t=0;
  if(l2>0){ t=((x-ax)*dx+(y-ay)*dy)/l2; if(t<0)t=0; if(t>1)t=1; }
  double ex=ax+t*dx-x, ey=ay+t*dy-y; return sqrt(ex*ex+ey*ey);
}
static double polydist(double x,double y){
  if(nv==1) return hypot(x-VU[0],y-VV[0]);
  if(nv>=3){ int inside=1; for(int i=0;i<nv;i++){ int j=(i+1)%nv;
      double cr=(VU[j]-VU[i])*(y-VV[i])-(VV[j]-VV[i])*(x-VU[i]); if(cr<-1e-15){inside=0;break;} }
    if(inside) return 0.0; }
  double d=1e18; for(int i=0;i<nv;i++){ int j=(i+1)%nv; if(nv==2&&i==1)break; double s=segdist(x,y,VU[i],VV[i],VU[j],VV[j]); if(s<d)d=s; }
  return d;
}

int main(void){
  if(scanf("%d %d",&N,&K)!=2) return 1;
  PL=malloc(sizeof(int)*N*K);
  for(int i=0;i<N*K;i++) if(scanf("%d",&PL[i])!=1) return 1;
  int mode; long long seed, iters; double T0,T1;
  if(scanf("%d %lld %lld %lf %lf",&mode,&seed,&iters,&T0,&T1)!=5) return 1;
  rs = 0x9E3779B97F4A7C15ULL ^ (unsigned long long)seed*2654435761ULL; for(int i=0;i<20;i++) rnd();
  L=calloc(N,sizeof(int)); in=calloc(N,sizeof(int));
  int *list=malloc(sizeof(int)*N), *pos=malloc(sizeof(int)*N), sz=0;
  for(int i=0;i<N;i++) pos[i]=-1;
  #define ADD(x) { in[x]=1; pos[x]=sz; list[sz++]=x; for(int t=0;t<K;t++) L[PL[(x)*K+t]]++; }
  #define DEL(x) { in[x]=0; int ps=pos[x]; list[ps]=list[--sz]; pos[list[ps]]=ps; pos[x]=-1; for(int t=0;t<K;t++) L[PL[(x)*K+t]]--; }
  if(mode==0){
    int C, size0; double w; if(scanf("%d %lf %d",&C,&w,&size0)!=3) return 1;
    while(sz<size0){ int x=rint_(N); if(!in[x]) ADD(x); }
    double F=0; for(int l=0;l<N;l++){ if(L[l]==0)F+=1; if(L[l]>C)F+=w*(L[l]-C); }
    long long it;
    for(it=0; it<iters && F>0.5; it++){
      double T=T0*pow(T1/T0,(double)it/iters);
      int x=rint_(N); double d=0;
      if(in[x]){ for(int t=0;t<K;t++){ int l=PL[x*K+t]; if(L[l]==1)d+=1; if(L[l]>C)d-=w; } }
      else { for(int t=0;t<K;t++){ int l=PL[x*K+t]; if(L[l]==0)d-=1; if(L[l]>=C)d+=w; } }
      if(d<=0 || rnd()<exp(-d/T)){ if(in[x]) DEL(x) else ADD(x); F+=d; }
    }
    printf("%.6f %lld\n",F,it);
  } else {
    int size; if(scanf("%d %d",&size,&nv)!=2) return 1;
    for(int i=0;i<nv;i++) if(scanf("%lf %lf",&VU[i],&VV[i])!=2) return 1;
    while(sz<size){ int x=rint_(N); if(!in[x]) ADD(x); }
    double m1=(double)size*K/N;
    double n3=N*m1*m1*m1, n4=n3*m1;
    double S3=0,S4=0; for(int l=0;l<N;l++){ double a=L[l]; S3+=a*(a-1)*(a-2); S4+=a*(a-1)*(a-2)*(a-3); }
    double F=polydist(S3/n3,S4/n4), best=F;
    long long it;
    for(it=0; it<iters && F>1e-9; it++){
      double T=T0*pow(T1/T0,(double)it/iters);
      int x=list[rint_(sz)], y=rint_(N); if(in[y]) continue;
      /* remove x then add y ; lines through both unchanged */
      double d3=0,d4=0;
      for(int t=0;t<K;t++){ int l=PL[x*K+t]; double a=L[l]; d3-=3*(a-1)*(a-2); d4-=4*(a-1)*(a-2)*(a-3); L[l]--; }
      for(int t=0;t<K;t++){ int l=PL[y*K+t]; double a=L[l]; d3+=3*a*(a-1); d4+=4*a*(a-1)*(a-2); L[l]++; }
      double Fn=polydist((S3+d3)/n3,(S4+d4)/n4);
      /* restore */
      for(int t=0;t<K;t++){ L[PL[y*K+t]]--; }
      for(int t=0;t<K;t++){ L[PL[x*K+t]]++; }
      if(Fn<=F || rnd()<exp(-(Fn-F)/T)){ DEL(x); ADD(y); S3+=d3; S4+=d4; F=Fn; if(F<best)best=F; }
    }
    printf("%.9f %lld\n",F,it);
  }
  for(int i=0;i<sz;i++) printf("%d ",list[i]); printf("\n");
  return 0;
}
