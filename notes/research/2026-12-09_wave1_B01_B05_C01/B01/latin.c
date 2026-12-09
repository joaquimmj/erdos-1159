// Search in class: S = union of graphs of k permutations sigma_i of F_p (pairwise disjoint),
// plus a set Minf of infinite points (slopes m in F_p^*). Loads on lines through (inf) and (0) are exactly k.
// Goal: for all m in F_p^*, b: 1 <= N_m(b) + [m in Minf] <= C, and 1<=|Minf|<=C.
// Local search: transposition moves in one sigma_i, plus toggling Minf. Objective: sum deficits + overloads.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
int p,k,C; int *sig; int *load; int *inf; // load[m*p+b]
static unsigned long long rs=88172645463325252ULL;
static inline unsigned long long xr(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static inline int rnd(int n){return xr()%n;}
static inline int bad(int L){ if(L<1) return 1-L; if(L>C) return L-C; return 0;}
int cost_line(int m,int b){return bad(load[m*p+b]+inf[m]);}
long total(){long t=0; for(int m=1;m<p;m++)for(int b=0;b<p;b++)t+=cost_line(m,b); int ni=0; for(int m=1;m<p;m++)ni+=inf[m]; t+=bad(ni)*0; return t;}
static inline void addpt(int x,int y,int d){ for(int m=1;m<p;m++){int b=((y-m*x)%p+p)%p; load[m*p+b]+=d;} }
int main(int argc,char**argv){p=atoi(argv[1]);k=atoi(argv[2]);C=atoi(argv[3]);long iters=atol(argv[4]); rs^=atol(argv[5])*2654435761ULL; double T0=atof(argv[6]);
 sig=malloc(sizeof(int)*k*p); load=calloc(p*p,sizeof(int)); inf=calloc(p,sizeof(int));
 // init: random disjoint permutations (retry)
 int *occ=calloc(p*p,sizeof(int));
 for(int i=0;i<k;i++){ int ok=0; while(!ok){ for(int x=0;x<p;x++)sig[i*p+x]=x; for(int x=p-1;x>0;x--){int j=rnd(x+1);int t=sig[i*p+x];sig[i*p+x]=sig[i*p+j];sig[i*p+j]=t;} ok=1; for(int x=0;x<p;x++) if(occ[x*p+sig[i*p+x]]) ok=0; }
   for(int x=0;x<p;x++){occ[x*p+sig[i*p+x]]=1; addpt(x,sig[i*p+x],1);} }
 inf[1]=1; // one infinite point
 long cur=total(), best=cur; double T=T0;
 for(long it=0;it<iters && cur>0;it++){
   T=T0*(1.0-(double)it/iters)+0.02;
   if(rnd(50)==0){ int m=1+rnd(p-1); int ni=0; for(int u=1;u<p;u++)ni+=inf[u]; if(inf[m]&&ni==1)continue; if(!inf[m]&&ni>=C)continue;
     long d=0; for(int b=0;b<p;b++){int L=load[m*p+b]; d+= bad(L+!inf[m])-bad(L+inf[m]);}
     if(d<=0 || exp(-d/T)*4294967296.0 > (double)(xr()&0xffffffff)){inf[m]^=1;cur+=d;} continue;}
   int i=rnd(k), x=rnd(p), x2=rnd(p); if(x==x2)continue; int y=sig[i*p+x], y2=sig[i*p+x2];
   if(occ[x*p+y2]||occ[x2*p+y])continue;
   // compute delta: affected lines: for each m, lines through (x,y),(x2,y2),(x,y2),(x2,y)
   long d=0; int bs[4];
   for(int m=1;m<p;m++){ bs[0]=((y-m*x)%p+p)%p; bs[1]=((y2-m*x2)%p+p)%p; bs[2]=((y2-m*x)%p+p)%p; bs[3]=((y-m*x2)%p+p)%p;
     int dl[4]={-1,-1,1,1};
     // merge duplicates
     for(int a=0;a<4;a++){ if(dl[a]==0)continue; for(int c=a+1;c<4;c++) if(bs[c]==bs[a]){dl[a]+=dl[c];dl[c]=0;} }
     for(int a=0;a<4;a++) if(dl[a]){int L=load[m*p+bs[a]]+inf[m]; d+=bad(L+dl[a])-bad(L);} }
   if(d<=0 || exp(-d/T)*4294967296.0 > (double)(xr()&0xffffffff)){
     addpt(x,y,-1);addpt(x2,y2,-1);occ[x*p+y]=0;occ[x2*p+y2]=0; sig[i*p+x]=y2;sig[i*p+x2]=y; addpt(x,y2,1);addpt(x2,y,1);occ[x*p+y2]=1;occ[x2*p+y]=1; cur+=d; if(cur<best)best=cur; }
 }
 cur=total(); int ni=0; for(int m=1;m<p;m++)ni+=inf[m];
 printf("p=%d k=%d C=%d final=%ld best=%ld ninf=%d size=%d\n",p,k,C,cur,best,ni,k*p+ni);
 if(cur==0){ // verify full plane: print profile
   int hist[64]={0}; for(int m=1;m<p;m++)for(int b=0;b<p;b++)hist[load[m*p+b]+inf[m]]++;
   printf("profile(other lines): "); for(int j=0;j<=C+1;j++)printf("%d ",hist[j]); printf("| verticals/horizontals load %d, linf load %d\n",k,ni);
   printf("SIG"); for(int i=0;i<k;i++){printf(" |");for(int x=0;x<p;x++)printf(" %d",sig[i*p+x]);} printf(" | INF"); for(int m=1;m<p;m++)if(inf[m])printf(" %d",m); printf("\n");
 }
}
