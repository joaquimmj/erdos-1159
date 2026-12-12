// simulated annealing: find S, |S|=s, in PG(2,p) with 1<=load<=C. cost = sum_l [load==0] + sum_l max(0,load-C)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
int p,N,C,s; int *pl; int *lp; // point->lines (p+1), line->points
int *load,*inS,*S;
unsigned long long rng=88172645463325252ULL; static inline unsigned long long xr(){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng;}
int cost_l(int x){ return x==0 ? 1 : (x>C? x-C:0);}
int main(int argc,char**argv){
  p=atoi(argv[1]);C=atoi(argv[2]);s=atoi(argv[3]); long iters=atol(argv[4]); rng+=atoi(argv[5]);
  N=p*p+p+1; int co[N][3]; int n=0;
  for(int x=0;x<p;x++)for(int y=0;y<p;y++){co[n][0]=x;co[n][1]=y;co[n][2]=1;n++;}
  for(int x=0;x<p;x++){co[n][0]=x;co[n][1]=1;co[n][2]=0;n++;} co[n][0]=1;co[n][1]=0;co[n][2]=0;n++;
  pl=malloc(sizeof(int)*N*(p+1)); int *cnt=calloc(N,sizeof(int));
  for(int P=0;P<N;P++)for(int l=0;l<N;l++) if((co[P][0]*co[l][0]+co[P][1]*co[l][1]+co[P][2]*co[l][2])%p==0) pl[P*(p+1)+cnt[P]++]=l;
  load=calloc(N,sizeof(int)); inS=calloc(N,sizeof(int)); S=malloc(sizeof(int)*s);
  for(int i=0;i<s;){int P=xr()%N; if(!inS[P]){inS[P]=1;S[i++]=P; for(int k=0;k<=p;k++) load[pl[P*(p+1)+k]]++;}}
  int cost=0; for(int l=0;l<N;l++) cost+=cost_l(load[l]);
  double T0=1.0,T1=0.05; int best=cost;
  for(long it=0; it<iters && cost>0; it++){
    double T=T0*pow(T1/T0,(double)it/iters);
    int i=xr()%s; int P=S[i]; int Q=xr()%N; if(inS[Q]) continue;
    int delta=0;
    for(int k=0;k<=p;k++){int l=pl[P*(p+1)+k]; delta+=cost_l(load[l]-1)-cost_l(load[l]); load[l]--;}
    for(int k=0;k<=p;k++){int l=pl[Q*(p+1)+k]; delta+=cost_l(load[l]+1)-cost_l(load[l]); load[l]++;}
    if(delta<=0 || exp(-delta/T)> (xr()%1000000)/1e6){ cost+=delta; inS[P]=0; inS[Q]=1; S[i]=Q; if(cost<best)best=cost;}
    else { for(int k=0;k<=p;k++) load[pl[Q*(p+1)+k]]--; for(int k=0;k<=p;k++) load[pl[P*(p+1)+k]]++; }
  }
  printf("p=%d C=%d s=%d final_cost=%d best=%d\n",p,C,s,cost,best);
  if(cost==0){ printf("SET"); for(int i=0;i<s;i++) printf(" %d",S[i]); printf("\n"); }
}
