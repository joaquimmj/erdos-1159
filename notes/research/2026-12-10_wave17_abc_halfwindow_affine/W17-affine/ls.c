// simulated annealing for affine cap-C blocking sets in AG(2,p), p prime
// usage: ls p C seed iters [target_size_penalty]
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int p,C; int *pl; // point->line list (p+1 each)
int *load; char *in;
static unsigned long long rs; static inline unsigned long long rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static inline int lid(int m,int t){return m*p+t;} // m<p: y=mx+t ; m==p: x=t
int cost1(int n){ return n==0?1:(n>C? n-C:0);}
int main(int argc,char**argv){
  p=atoi(argv[1]);C=atoi(argv[2]);rs=atoll(argv[3])*2654435761ULL+1;long long iters=atoll(argv[4]);
  int N=p*p,NL=p*p+p; pl=malloc(sizeof(int)*N*(p+1)); load=calloc(NL,sizeof(int)); in=calloc(N,1);
  for(int x=0;x<p;x++)for(int y=0;y<p;y++){int P=x*p+y; for(int m=0;m<p;m++){int t=((y-m*x)%p+p)%p; pl[P*(p+1)+m]=lid(m,t);} pl[P*(p+1)+p]=lid(p,x);}
  // init random ~2p points
  for(int i=0;i<2*p;i++){int P=rnd()%N; if(!in[P]){in[P]=1; for(int j=0;j<=p;j++)load[pl[P*(p+1)+j]]++;}}
  int cost=0; for(int l=0;l<NL;l++)cost+=cost1(load[l]);
  double T=2.0; int best=1<<30;
  for(long long it=0;it<iters;it++){
    int P=rnd()%N; int d=0; int s=in[P]?-1:1;
    for(int j=0;j<=p;j++){int l=pl[P*(p+1)+j]; d+=cost1(load[l]+s)-cost1(load[l]);}
    if(d<=0 || (double)(rnd()%1000000)/1e6 < exp(-d/T)){
      in[P]^=1; for(int j=0;j<=p;j++)load[pl[P*(p+1)+j]]+=s; cost+=d;
      if(cost<best){best=cost;}
      if(cost==0){int sz=0;for(int i=0;i<N;i++)sz+=in[i]; printf("FOUND p=%d C=%d size=%d it=%lld\nS=",p,C,sz,it); for(int i=0;i<N;i++)if(in[i])printf("%d ",i); printf("\n"); return 0;}
    }
    if(it%1000==0){T*=0.9995; if(T<0.08)T=0.6;}
  }
  printf("FAIL p=%d C=%d best=%d\n",p,C,best); return 1;
}
