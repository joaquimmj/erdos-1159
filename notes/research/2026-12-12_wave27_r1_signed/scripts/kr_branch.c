/* kr_branch.c -- same search space and output as kr_exact.c, but positives are chosen by
   exact-cover branching: pick the generic class gam* with the smallest load (< 1; ties: fewest
   free candidate orbits c with N_r(c gam*) > 0), branch on each (c, weight) and forbid c in
   later branches.  Knapsack prune: the total deficit must be removable by the remaining
   positive weight (each unit removes at most max_c sum_gam min(N(c gam), deficit)).  When every load is >= 1, any further positive orbits are enumerated in
   increasing order among the non-forbidden ones.  Extra prune: deficit(gam) <= wleft * maxN.
   Budgets: total positive weight <= WPOS, at most BMAX orbits of weight >= 2 (defaults: C+NNEG, all).
   usage: kr_branch p r C NNEG WMAX [maxprint [WPOS [BMAX]]] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int p,r,C,NNEG,WMAX,maxprint,WPOS,BMAX,nb=0; static int *N,*inv,*lg,nd,*D,*DN,g,g2,maxN;
static long long nsol=0,nodes=0;
static long long pw(long long a,long long e){long long x=1;a%=p;while(e){if(e&1)x=x*a%p;a=a*a%p;e>>=1;}return x;}
static int gcdi(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
static int Mset[16],Pc[64],Pw[64],np; static char *used; /* 1: in M or P, 2: forbidden */
static void check_full(int *L){
  for(int gm=1;gm<p;gm++) if(L[gm]<1||L[gm]>C) return;
  int s=-NNEG; for(int i=0;i<np;i++) s+=Pw[i];
  int S3[64]={0},S4[64]={0};
  for(int i=0;i<NNEG;i++){S3[lg[Mset[i]]%g]-=1;S4[lg[Mset[i]]%g2]-=1;}
  for(int i=0;i<np;i++){S3[lg[Pc[i]]%g]+=Pw[i];S4[lg[Pc[i]]%g2]+=Pw[i];}
  static const int VV[4][3]={{1,1,1},{0,1,1},{1,0,1},{1,1,0}}; int okmask=0;
  for(int vm=0;vm<4;vm++){const int*v=VV[vm]; int ok=1;
    if(v[1]+s<1||v[1]+s>C) ok=0;
    for(int j=0;j<g&&ok;j++){int x=v[0]+g*S3[j]; if(x<1||x>C) ok=0;}
    for(int j=0;j<g2&&ok;j++){int x=v[2]+g2*S4[j]; if(x<1||x>C) ok=0;}
    if(ok) okmask|=1<<vm; }
  if(!okmask) return;
  nsol++;
  if(nsol<=maxprint){ printf("SOL M=");for(int i=0;i<NNEG;i++)printf("%s%d",i?",":"",Mset[i]);
    printf(" P=");for(int i=0;i<np;i++)printf("%s%d:%d",i?",":"",Pc[i],Pw[i]);
    printf(" vmask=%d\n",okmask); fflush(stdout);}
}
/* add orbit c with weight w to nl (copy of L); return 0 if some load exceeds C */
static int addchk(const int *L,int *nl,int c,int w){memcpy(nl,L,sizeof(int)*p);
  for(int i=0;i<nd;i++){int gm=(int)((long long)D[i]*inv[c]%p); nl[gm]+=w*DN[i]; if(nl[gm]>C) return 0;} return 1;}
/* phase 2: all loads >= 1; enumerate extra orbits c >= start, not used/forbidden */
static void extras(int start,int *L,int wleft){
  nodes++; check_full(L); if(wleft<=0) return;
  int *nl=malloc(sizeof(int)*p);
  for(int c=start;c<p;c++){ if(used[c]) continue;
    for(int w=1;w<=WMAX&&w<=wleft;w++){ if(w>=2&&nb>=BMAX) break; if(!addchk(L,nl,c,w)) break;
      used[c]=1;Pc[np]=c;Pw[np]=w;np++;nb+=(w>=2); extras(c+1,nl,wleft-w); nb-=(w>=2);np--; used[c]=0; } }
  free(nl);
}
static void branch(int *L,int wleft){
  nodes++;
  int best=-1,bestcnt=1<<30;
  /* branching class: the smallest load (largest deficit); among those, fewest free candidates */
  int minL=1; for(int gm=1;gm<p;gm++) if(L[gm]<minL) minL=L[gm];
  if(minL<1 && 1-minL>wleft*maxN) return; /* cannot be repaired */
  if(minL<1) for(int gm=1;gm<p;gm++) if(L[gm]==minL){
    int cnt=0; for(int i=0;i<nd;i++){int c=(int)((long long)D[i]*inv[gm]%p); if(!used[c]) cnt++;}
    if(cnt<bestcnt){bestcnt=cnt;best=gm; if(cnt==0) return;} }
  if(best<0){ extras(1,L,wleft); return; }
  if(wleft<=0) return;
  /* knapsack bound: total deficit D must be coverable; one unit of positive weight on orbit c
     removes at most gain(c) = sum_gam min(N(c gam), deficit(gam)) of it (subadditive). */
  { long long Dt=0; for(int gm=1;gm<p;gm++) if(L[gm]<1) Dt+=1-L[gm];
    long long gmax=0;
    for(int c=1;c<p&&gmax*wleft<Dt;c++){ if(used[c]) continue; long long gn=0;
      for(int i=0;i<nd;i++){int gm=(int)((long long)D[i]*inv[c]%p); if(L[gm]<1){int d=1-L[gm]; gn+= DN[i]<d?DN[i]:d;}}
      if(gn>gmax) gmax=gn; }
    if(gmax*wleft<Dt) return; }
  int *nl=malloc(sizeof(int)*p); int fb[1024]; int nf=0;
  for(int i=0;i<nd;i++){ int c=(int)((long long)D[i]*inv[best]%p); if(used[c]) continue;
    for(int w=1;w<=WMAX&&w<=wleft;w++){ if(w>=2&&nb>=BMAX) break; if(!addchk(L,nl,c,w)) break;
      used[c]=1;Pc[np]=c;Pw[np]=w;np++;nb+=(w>=2); branch(nl,wleft-w); nb-=(w>=2);np--; used[c]=0; }
    used[c]=2; fb[nf++]=c; }
  for(int i=0;i<nf;i++) used[fb[i]]=0;
  free(nl);
}
static void dfsM(int depth,int start,int *L){
  if(depth==NNEG){
    for(int gm=1;gm<p;gm++) if(L[gm]>C) return;
    if(NNEG==0){ /* scaling: 1 in P */
      int *nl=malloc(sizeof(int)*p);
      for(int w=1;w<=WMAX;w++){ if(w>=2&&BMAX<1) break; if(!addchk(L,nl,1,w)) break; used[1]=1;Pc[0]=1;Pw[0]=w;np=1;nb=(w>=2); branch(nl,WPOS-w); nb=0;np=0; used[1]=0; }
      free(nl);
    } else { np=0; branch(L,WPOS); }
    return; }
  int *nl=malloc(sizeof(int)*p);
  for(int c=start;c<p;c++){ memcpy(nl,L,sizeof(int)*p);
    for(int i=0;i<nd;i++){int gm=(int)((long long)D[i]*inv[c]%p); nl[gm]-=DN[i];}
    /* NNEG == 2: {1,c} and {1,1/c} are equivalent under scaling, keep c <= 1/c */
    if(!(NNEG==2&&depth==1&&inv[c]<c)){ Mset[depth]=c; used[c]=1; dfsM(depth+1,c+1,nl); used[c]=0; }
    if(depth==0) break; }
  free(nl);
}
int main(int argc,char**argv){
  p=atoi(argv[1]);r=atoi(argv[2]);C=atoi(argv[3]);NNEG=atoi(argv[4]);WMAX=atoi(argv[5]);maxprint=argc>6?atoi(argv[6]):20; WPOS=argc>7?atoi(argv[7]):C+NNEG; BMAX=argc>8?atoi(argv[8]):1000;
  N=calloc(p,sizeof(int));inv=calloc(p,sizeof(int));lg=calloc(p,sizeof(int));used=calloc(p,1);
  for(int u=1;u<p-1;u++){long long w=(long long)(u+1)*pw(pw(u,r),p-2)%p;N[w]++;}
  for(int x=1;x<p;x++)inv[x]=(int)pw(x,p-2);
  D=malloc(sizeof(int)*p);DN=malloc(sizeof(int)*p);nd=0;maxN=0;for(int d=1;d<p;d++)if(N[d]){D[nd]=d;DN[nd]=N[d];nd++;if(N[d]>maxN)maxN=N[d];}
  maxN*=WMAX;
  g=gcdi(r,p-1);g2=gcdi(r-1,p-1);
  int gen=0; for(int a=2;a<p&&!gen;a++){int ok=1; int m=p-1; for(int q=2;q<=m;q++) if(m%q==0){ if(pw(a,(p-1)/q)==1){ok=0;break;} while(m%q==0)m/=q; } if(ok)gen=a;}
  {long long x=1; for(int i=0;i<p-1;i++){lg[x]=i;x=x*gen%p;}}
  int *L=calloc(p,sizeof(int)); dfsM(0,1,L);
  printf("SUMMARY p=%d r=%d C=%d nneg=%d wmax=%d wpos=%d bmax=%d nsol=%lld nodes=%lld\n",p,r,C,NNEG,WMAX,WPOS,BMAX,nsol,nodes);
  return 0;
}
