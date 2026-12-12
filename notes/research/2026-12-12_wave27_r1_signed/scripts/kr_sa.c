/* kr_sa.c -- randomized local search for the signed K_r relaxation.
   Unknowns: curve-orbit weights w_c in {lo..2} (c in F_p^*), vertex weights v in {0,1}^3
   (an assumption, not forced: integer vertex weights such as (-1,2,2) or (2,0,1) also satisfy
   the three side lines; side orbits are fixed at 0; see memo).
   Constraints (1-D reduction): generic lines  L(gam) = sum_c w_c N_r(c*gam) in [1,C];
   pencil of (0:1:0): v2 + sum w in [1,C]; pencil of (1:0:0): v1 + g*sum_{c: b/c in P_g} w_c;
   pencil of (0:0:1): v3 + g'*sum_{c: a/c in P_g'} w_c; sides: v_i+v_j in [1,C].
   usage: kr_sa p r C lo seed maxiter  -> prints "SOL v1 v2 v3 | c:w ..." or "NONE best=..." */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int p,r,C,lo; static long long pw(long long a,long long e){long long x=1;a%=p;while(e){if(e&1)x=x*a%p;a=a*a%p;e>>=1;}return x;}
static int gcdi(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
static unsigned long long rs; static inline unsigned long long rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static inline int viol(int x){return x<1?1-x:(x>C?x-C:0);}
int main(int argc,char**argv){
  p=atoi(argv[1]);r=atoi(argv[2]);C=atoi(argv[3]);lo=atoi(argv[4]);rs=0x9E3779B97F4A7C15ULL^(unsigned long long)atoll(argv[5])*2654435761ULL;
  long long maxit=atoll(argv[6]);
  int *N=calloc(p,sizeof(int)),*inv=calloc(p,sizeof(int));
  for(int u=1;u<p-1;u++){long long w=(long long)(u+1)*pw(pw(u,r),p-2)%p;N[w]++;}
  for(int x=1;x<p;x++)inv[x]=(int)pw(x,p-2);
  int nd=0,*D=malloc(sizeof(int)*p),*DN=malloc(sizeof(int)*p); for(int d=1;d<p;d++) if(N[d]){D[nd]=d;DN[nd]=N[d];nd++;}
  int g=gcdi(r,p-1),g2=gcdi(r-1,p-1);
  /* coset index of x mod P_g: via discrete log */
  int gen=0; for(int a=2;a<p;a++){int ok=1; for(int q=2;q<=p-1;q++) if((p-1)%q==0){int pr=1;for(int s=2;s*s<=q;s++)if(q%s==0)pr=0; if(pr && pw(a,(p-1)/q)==1){ok=0;break;}} if(ok){gen=a;break;}}
  int *lg=calloc(p,sizeof(int)); {long long x=1; for(int i=0;i<p-1;i++){lg[x]=i;x=x*gen%p;}}
  int *w=calloc(p,sizeof(int)),*L=calloc(p,sizeof(int)); int S3[64],S4[64]; int v[3];
  int bestglob=1<<30;
  for(int vm=0;vm<4;vm++){ /* v patterns with >=2 ones */
    int VV[4][3]={{1,1,1},{0,1,1},{1,0,1},{1,1,0}}; v[0]=VV[vm][0];v[1]=VV[vm][1];v[2]=VV[vm][2];
    memset(w,0,sizeof(int)*p); memset(L,0,sizeof(int)*p); memset(S3,0,sizeof S3); memset(S4,0,sizeof S4); int s=0;
    /* cost */
    #define COSTALL() ({int cc=0; for(int gm=1;gm<p;gm++) cc+=viol(L[gm]); cc+=viol(v[1]+s); for(int j=0;j<g;j++) cc+=viol(v[0]+g*S3[j]); for(int j=0;j<g2;j++) cc+=viol(v[2]+g2*S4[j]); cc;})
    int cost=COSTALL(); int best=cost; double T0=2.0;
    long long it;
    for(it=0;it<maxit && cost>0;it++){
      int c=1+rnd()%(p-1); int nv=lo+rnd()%(3-lo); if(nv==w[c]) continue; int dw=nv-w[c];
      int dc=0;
      for(int i=0;i<nd;i++){int gm=(int)((long long)D[i]*inv[c]%p); int o=L[gm]; dc+=viol(o+dw*DN[i])-viol(o);}
      /* pencil of (1:0:0): line y=bz, meets Gamma_c iff b/c in P_g: coset j of b equals coset of c */
      int jc3=lg[c]%g, jc4=lg[c]%g2;
      dc+=viol(v[1]+s+dw)-viol(v[1]+s);
      dc+=viol(v[0]+g*(S3[jc3]+dw))-viol(v[0]+g*S3[jc3]);
      dc+=viol(v[2]+g2*(S4[jc4]+dw))-viol(v[2]+g2*S4[jc4]);
      double T=T0*(1.0-(double)it/maxit)+0.05;
      if(dc<=0 || (rnd()%1000000)/1e6 < __builtin_exp(-dc/T)){
        for(int i=0;i<nd;i++){int gm=(int)((long long)D[i]*inv[c]%p); L[gm]+=dw*DN[i];}
        w[c]=nv; s+=dw; S3[jc3]+=dw; S4[jc4]+=dw; cost+=dc; if(cost<best)best=cost;
      }
    }
    if(cost==0){ if(COSTALL()!=0){fprintf(stderr,"internal mismatch\n");return 2;}
      printf("SUMMARY SOL p=%d r=%d C=%d v=%d%d%d it=%lld |",p,r,C,v[0],v[1],v[2],it); for(int c=1;c<p;c++) if(w[c]) printf(" %d:%d",c,w[c]); printf("\n"); return 0; }
    if(best<bestglob)bestglob=best;
  }
  printf("SUMMARY NONE p=%d r=%d C=%d best=%d\n",p,r,C,bestglob); return 0;
}
