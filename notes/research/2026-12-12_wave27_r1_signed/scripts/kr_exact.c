/* kr_exact.c -- exhaustive search in the 1-D reduction of the K_r family, with an optional
   signed part.  Weights: NNEG curve orbits of weight -1 (set M), any number of orbits of weight
   1..WMAX (set P), M and P disjoint; vertex weights v in {0,1}^3 (an assumption, not forced:
   integer vertex weights such as (-1,2,2) or (2,0,1) also satisfy the side lines; see memo).
   Normalisation by the scaling symmetry c -> s c: 1 in M if NNEG>0, else 1 in P.
   Loads: generic L(gam) = sum_c w_c N_r(c gam) in [1,C]; pencil (0:1:0): v2 + sum w;
   pencil (1:0:0): v1 + g * (sum of w over c with b/c in P_g), every coset of P_g;
   pencil (0:0:1): v3 + g' * (same with P_g'); sides v_i + v_j.
   Pruning: positives are added in increasing c; since they only raise loads, a partial
   generic load > C + 0 (after M is fixed) is dead; net weight sum(P) - NNEG <= C.
   usage: kr_exact p r C NNEG WMAX [maxprint]
   output: one line per full solution (with all valid vertex patterns), then a summary line
   "SUMMARY p r C NNEG WMAX nsol=<count of (M,P) with some valid v> nodes=<dfs nodes>". */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int p,r,C,NNEG,WMAX,maxprint; static int *N,*inv,*lg,nd,*D,*DN,g,g2;
static long long nsol=0,nodes=0;
static long long pw(long long a,long long e){long long x=1;a%=p;while(e){if(e&1)x=x*a%p;a=a*a%p;e>>=1;}return x;}
static int gcdi(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
static int Mset[16],Pc[64],Pw[64],np; static int *inM;
static void addorb(int *L,int c,int w){for(int i=0;i<nd;i++){int gm=(int)((long long)D[i]*inv[c]%p);L[gm]+=w*DN[i];}}
static int netsum(void){int s=-NNEG;for(int i=0;i<np;i++)s+=Pw[i];return s;}
static void check_full(int *L){
  for(int gm=1;gm<p;gm++) if(L[gm]<1||L[gm]>C) return;
  int s=netsum(); int S3[64]={0},S4[64]={0};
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
    printf(" vmask=%d\n",okmask);}
}
static void dfsP(int start,int *L,int wleft){
  nodes++;
  /* is current state a full solution? (all loads >= 1) */
  int cov=1; for(int gm=1;gm<p;gm++) if(L[gm]<1){cov=0;break;}
  if(cov) check_full(L);
  if(wleft<=0) return;
  int *nl=malloc(sizeof(int)*p);
  for(int c=start;c<p;c++){ if(inM[c]) continue;
    for(int w=1;w<=WMAX&&w<=wleft;w++){
      int ok=1; memcpy(nl,L,sizeof(int)*p);
      for(int i=0;i<nd;i++){int gm=(int)((long long)D[i]*inv[c]%p); nl[gm]+=w*DN[i]; if(nl[gm]>C){ok=0;break;}}
      if(!ok) break; /* weight w+1 is worse */
      Pc[np]=c;Pw[np]=w;np++; dfsP(c+1,nl,wleft-w); np--; }
  }
  free(nl);
}
static void dfsM(int depth,int start,int *L){
  if(depth==NNEG){ /* positives: total positive weight <= C + NNEG (net sum <= C) */
    int *l2=malloc(sizeof(int)*p); memcpy(l2,L,sizeof(int)*p);
    if(NNEG==0){ /* 1 in P */
      for(int w=1;w<=WMAX;w++){ memcpy(l2,L,sizeof(int)*p); addorb(l2,1,w); int ok=1;
        for(int gm=1;gm<p;gm++) if(l2[gm]>C){ok=0;break;} if(!ok) break;
        Pc[0]=1;Pw[0]=w;np=1; dfsP(2,l2,C-w); np=0; }
    } else {
      /* upper-load pruning is only valid once all negatives are in: L <= C must hold at the end,
         positives only raise loads, so require partial L (with M) <= C now */
      int ok=1; for(int gm=1;gm<p;gm++) if(l2[gm]>C){ok=0;break;}
      if(ok){np=0; dfsP(1,l2,C+NNEG);}
    }
    free(l2); return; }
  int *nl=malloc(sizeof(int)*p);
  for(int c=start;c<p;c++){ memcpy(nl,L,sizeof(int)*p); addorb(nl,c,-1); Mset[depth]=c; inM[c]=1;
    dfsM(depth+1,c+1,nl); inM[c]=0; if(depth==0) break; /* first negative is c=1 */ }
  free(nl);
}
int main(int argc,char**argv){
  p=atoi(argv[1]);r=atoi(argv[2]);C=atoi(argv[3]);NNEG=atoi(argv[4]);WMAX=atoi(argv[5]);maxprint=argc>6?atoi(argv[6]):20;
  N=calloc(p,sizeof(int));inv=calloc(p,sizeof(int));lg=calloc(p,sizeof(int));inM=calloc(p,sizeof(int));
  for(int u=1;u<p-1;u++){long long w=(long long)(u+1)*pw(pw(u,r),p-2)%p;N[w]++;}
  for(int x=1;x<p;x++)inv[x]=(int)pw(x,p-2);
  D=malloc(sizeof(int)*p);DN=malloc(sizeof(int)*p);nd=0;for(int d=1;d<p;d++)if(N[d]){D[nd]=d;DN[nd]=N[d];nd++;}
  g=gcdi(r,p-1);g2=gcdi(r-1,p-1);
  int gen=0; for(int a=2;a<p&&!gen;a++){int ok=1; int m=p-1; for(int q=2;q<=m;q++) if(m%q==0){ if(pw(a,(p-1)/q)==1){ok=0;break;} while(m%q==0)m/=q; } if(ok)gen=a;}
  {long long x=1; for(int i=0;i<p-1;i++){lg[x]=i;x=x*gen%p;}}
  int *L=calloc(p,sizeof(int));
  if(NNEG==0) dfsM(0,1,L); else dfsM(0,1,L);
  printf("SUMMARY p=%d r=%d C=%d nneg=%d wmax=%d nsol=%lld nodes=%lld\n",p,r,C,NNEG,WMAX,nsol,nodes);
  return 0;
}
