/* kr_signed.c -- exhaustive search for the signed K_r relaxation in the exact 1-D reduction.
   Curve-orbit weights w_c in {-1, 0, 1, .., WMAX}; vertex weights in {0,1} (an assumption, not forced; see memo).
   Budgets (from the second-moment identity, see memo / moment_filter.py):
     at most NMAX orbits of weight -1, total positive weight <= WPOS, at most BMAX orbits of weight >= 2.
   Normalisation (scaling c -> t c): the orbit c = 1 has nonzero weight.
   Search: violation-driven branching.  At a node pick a generic class gam with load < 1 (needs a
   new positive orbit through it) or load > C (needs a new negative orbit), the one with the fewest
   candidate orbits; branch on each candidate (and weight), forbidding that orbit for the same sign
   in later sibling branches.  When no generic load is violated the state is checked in full
   (generic + vertex pencils) and then extended by "free" orbits (any sign) chosen in increasing
   order, each followed again by violation-driven branching.  Complete; duplicates possible
   (removed by the caller from the printed lists).
   usage: kr_signed p r C NMAX WMAX WPOS BMAX [maxprint]
   output: SOL lines "SOL w=c:w,c:w,... vmask=m"; SUMMARY line with hits and nodes. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int p,r,C,NMAX,WMAX,WPOS,BMAX,maxprint; static int *N,*inv,*lg,nd,*D,*DN,g,g2,maxN;
static long long hits=0,nodes=0,nodecap=0; static int aborted=0;
static long long pw(long long a,long long e){long long x=1;a%=p;while(e){if(e&1)x=x*a%p;a=a*a%p;e>>=1;}return x;}
static int gcdi(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
static int *wt;            /* current weight of orbit c */
static char *fpos,*fneg;   /* forbidden for positive / negative in this subtree */
static int sel[128],nsel;  /* chosen orbits */
static int npos_w,nneg,nb; /* positive weight, number of negatives, number of weight>=2 */
static void apply(int *L,int c,int dw){for(int i=0;i<nd;i++){int gm=(int)((long long)D[i]*inv[c]%p);L[gm]+=dw*DN[i];}}
static void check_full(int *L){
  for(int gm=1;gm<p;gm++) if(L[gm]<1||L[gm]>C) return;
  int s=npos_w-nneg; int S3[64]={0},S4[64]={0};
  for(int i=0;i<nsel;i++){int c=sel[i];S3[lg[c]%g]+=wt[c];S4[lg[c]%g2]+=wt[c];}
  static const int VV[4][3]={{1,1,1},{0,1,1},{1,0,1},{1,1,0}}; int okmask=0;
  for(int vm=0;vm<4;vm++){const int*v=VV[vm]; int ok=1;
    if(v[1]+s<1||v[1]+s>C) ok=0;
    for(int j=0;j<g&&ok;j++){int x=v[0]+g*S3[j]; if(x<1||x>C) ok=0;}
    for(int j=0;j<g2&&ok;j++){int x=v[2]+g2*S4[j]; if(x<1||x>C) ok=0;}
    if(ok) okmask|=1<<vm; }
  if(!okmask) return;
  hits++;
  if(hits<=maxprint){ int tmp[128]; int m=nsel; memcpy(tmp,sel,sizeof(int)*m);
    for(int i=0;i<m;i++)for(int j=i+1;j<m;j++) if(tmp[j]<tmp[i]){int t=tmp[i];tmp[i]=tmp[j];tmp[j]=t;}
    printf("SOL w=");for(int i=0;i<m;i++)printf("%s%d:%d",i?",":"",tmp[i],wt[tmp[i]]);printf(" vmask=%d\n",okmask);fflush(stdout);}
}
static void search(int *L,int freestart);
/* try adding orbit c with weight w (w=-1 or 1..WMAX); recurse */
static void tryadd(int *L,int c,int w,int freestart){
  if(w<0){ if(nneg>=NMAX) return; } else { if(npos_w+w>WPOS) return; if(w>=2&&nb>=BMAX) return; }
  int *nl=malloc(sizeof(int)*p); memcpy(nl,L,sizeof(int)*p); apply(nl,c,w);
  wt[c]=w; sel[nsel++]=c; if(w<0)nneg++; else {npos_w+=w; if(w>=2)nb++;}
  search(nl,freestart);
  nsel--; wt[c]=0; if(w<0)nneg--; else {npos_w-=w; if(w>=2)nb--;}
  free(nl);
}
static void search(int *L,int freestart){
  nodes++; if(nodecap&&nodes>nodecap){aborted=1;return;}
  int Rpos=WPOS-npos_w, Rneg=NMAX-nneg;
  int best=-1,bestcnt=1<<30,bestkind=0;
  for(int gm=1;gm<p;gm++){
    int x=L[gm]; if(x>=1&&x<=C) continue;
    if(x<1 && 1-x>Rpos*maxN) return;
    if(x>C && x-C>Rneg*3*0+Rneg*(maxN/WMAX)) return;
    int kind=(x<1)?1:-1, cnt=0;
    for(int i=0;i<nd;i++){int c=(int)((long long)D[i]*inv[gm]%p); if(wt[c]) continue; if(kind>0?fpos[c]:fneg[c]) continue; cnt++;}
    if(cnt==0) return;
    if(cnt<bestcnt){bestcnt=cnt;best=gm;bestkind=kind;}
  }
  if(best<0){ /* all generic loads valid */
    check_full(L);
    /* free extensions: any orbit c >= freestart, not used, any sign/weight allowed by forbids */
    for(int c=freestart;c<p;c++){ if(wt[c]) continue;
      if(!fneg[c]) tryadd(L,c,-1,c+1);
      if(!fpos[c]) for(int w=1;w<=WMAX;w++) tryadd(L,c,w,c+1);
      if(aborted) return; }
    return; }
  int fb[2048]; int nf=0;
  for(int i=0;i<nd;i++){ int c=(int)((long long)D[i]*inv[best]%p); if(wt[c]) continue;
    if(bestkind>0){ if(fpos[c]) continue; for(int w=1;w<=WMAX;w++) tryadd(L,c,w,freestart); fpos[c]=1; }
    else { if(fneg[c]) continue; tryadd(L,c,-1,freestart); fneg[c]=1; }
    fb[nf++]=c; if(aborted) break; }
  for(int i=0;i<nf;i++){ if(bestkind>0) fpos[fb[i]]=0; else fneg[fb[i]]=0; }
}
int main(int argc,char**argv){
  p=atoi(argv[1]);r=atoi(argv[2]);C=atoi(argv[3]);NMAX=atoi(argv[4]);WMAX=atoi(argv[5]);WPOS=atoi(argv[6]);BMAX=atoi(argv[7]);
  maxprint=argc>8?atoi(argv[8]):20; nodecap=argc>9?atoll(argv[9]):0;
  N=calloc(p,sizeof(int));inv=calloc(p,sizeof(int));lg=calloc(p,sizeof(int));wt=calloc(p,sizeof(int));fpos=calloc(p,1);fneg=calloc(p,1);
  for(int u=1;u<p-1;u++){long long w=(long long)(u+1)*pw(pw(u,r),p-2)%p;N[w]++;}
  for(int x=1;x<p;x++)inv[x]=(int)pw(x,p-2);
  D=malloc(sizeof(int)*p);DN=malloc(sizeof(int)*p);nd=0;maxN=0;for(int d=1;d<p;d++)if(N[d]){D[nd]=d;DN[nd]=N[d];nd++;if(N[d]>maxN)maxN=N[d];}
  maxN*=WMAX;
  g=gcdi(r,p-1);g2=gcdi(r-1,p-1);
  int gen=0; for(int a=2;a<p&&!gen;a++){int ok=1; int m=p-1; for(int q=2;q<=m;q++) if(m%q==0){ if(pw(a,(p-1)/q)==1){ok=0;break;} while(m%q==0)m/=q; } if(ok)gen=a;}
  {long long x=1; for(int i=0;i<p-1;i++){lg[x]=i;x=x*gen%p;}}
  int *L=calloc(p,sizeof(int));
  /* root: orbit 1 has nonzero weight */
  tryadd(L,1,-1,2); for(int w=1;w<=WMAX;w++) tryadd(L,1,w,2);
  printf("SUMMARY p=%d r=%d C=%d nmax=%d wmax=%d wpos=%d bmax=%d hits=%lld nodes=%lld %s\n",p,r,C,NMAX,WMAX,WPOS,BMAX,hits,nodes,aborted?"ABORTED":"COMPLETE");
  return 0;
}
