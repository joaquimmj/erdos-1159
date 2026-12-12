// Fixed-size swap annealing for cap-C blocking sets of PG(2,p), p prime.
// usage: sa3 p C s iters seed restarts
// cost = #(lines with load 0) + sum max(0, load-C)
// move: remove point P in S (biased: on overloaded line), add Q not in S (biased: on empty line)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
int p,N,C,s; int *pl,*lp; int *load,*inS,*S,*posS;
int *badl,*badpos,nbad; // lines with cost>0
unsigned long long rng=88172645463325252ULL;
static inline unsigned long long xr(){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng;}
static inline double ur(){return (xr()>>11)*(1.0/9007199254740992.0);}
static inline int cl(int x){return x==0?1:(x>C?(x-C)*(x-C):0);}
static void updbad(int l){ int b=cl(load[l])>0; if(b && badpos[l]<0){badpos[l]=nbad;badl[nbad++]=l;} else if(!b && badpos[l]>=0){int k=badpos[l]; int m=badl[--nbad]; badl[k]=m; badpos[m]=k; badpos[l]=-1;} }
int main(int argc,char**argv){
  p=atoi(argv[1]);C=atoi(argv[2]);s=atoi(argv[3]); long iters=atol(argv[4]); rng+=977*atoi(argv[5]); int restarts=argc>6?atoi(argv[6]):1;
  double T0=argc>7?atof(argv[7]):0.8, T1=argc>8?atof(argv[8]):0.08;
  for(int i=0;i<10;i++)xr();
  N=p*p+p+1; int (*co)[3]=malloc(sizeof(int)*3*N); int n=0;
  for(int x=0;x<p;x++)for(int y=0;y<p;y++){co[n][0]=x;co[n][1]=y;co[n][2]=1;n++;}
  for(int x=0;x<p;x++){co[n][0]=x;co[n][1]=1;co[n][2]=0;n++;} co[n][0]=1;co[n][1]=0;co[n][2]=0;n++;
  pl=malloc(sizeof(int)*N*(p+1)); lp=malloc(sizeof(int)*N*(p+1)); int *cnt=calloc(N,sizeof(int)),*cnt2=calloc(N,sizeof(int));
  for(int P=0;P<N;P++)for(int l=0;l<N;l++) if((co[P][0]*co[l][0]+co[P][1]*co[l][1]+co[P][2]*co[l][2])%p==0){pl[P*(p+1)+cnt[P]++]=l; lp[l*(p+1)+cnt2[l]++]=P;}
  load=calloc(N,sizeof(int)); inS=calloc(N,sizeof(int)); S=malloc(sizeof(int)*s); posS=malloc(sizeof(int)*N);
  badl=malloc(sizeof(int)*N); badpos=malloc(sizeof(int)*N);
  for(int r=0;r<restarts;r++){
    memset(load,0,sizeof(int)*N); memset(inS,0,sizeof(int)*N);
    for(int i=0;i<s;){int P=xr()%N; if(!inS[P]){inS[P]=1;posS[P]=i;S[i++]=P; for(int k=0;k<=p;k++) load[pl[P*(p+1)+k]]++;}}
    nbad=0; for(int l=0;l<N;l++)badpos[l]=-1; int cost=0; for(int l=0;l<N;l++){cost+=cl(load[l]); updbad(l);}
    int best=cost;
    for(long it=0; it<iters && cost>0; it++){
      double T=T0*pow(T1/T0,(double)it/iters);
      int P,Q;
      // choose P in S
      if(nbad>0 && ur()<0.5){ int l=badl[xr()%nbad]; if(load[l]>C){ do{P=lp[l*(p+1)+xr()%(p+1)];}while(!inS[P]); } else P=S[xr()%s]; } else P=S[xr()%s];
      if(nbad>0 && ur()<0.7){ int l=badl[xr()%nbad]; if(load[l]==0){ Q=lp[l*(p+1)+xr()%(p+1)]; } else Q=xr()%N; } else Q=xr()%N;
      if(inS[Q]) continue;
      int delta=0;
      for(int k=0;k<=p;k++){int l=pl[P*(p+1)+k]; delta+=cl(load[l]-1)-cl(load[l]); load[l]--;}
      for(int k=0;k<=p;k++){int l=pl[Q*(p+1)+k]; delta+=cl(load[l]+1)-cl(load[l]); load[l]++;}
      if(delta<=0 || exp(-delta/T)>ur()){ cost+=delta; inS[P]=0; inS[Q]=1; int i=posS[P]; S[i]=Q; posS[Q]=i;
        for(int k=0;k<=p;k++){updbad(pl[P*(p+1)+k]); updbad(pl[Q*(p+1)+k]);} if(cost<best)best=cost;}
      else { for(int k=0;k<=p;k++) load[pl[Q*(p+1)+k]]--; for(int k=0;k<=p;k++) load[pl[P*(p+1)+k]]++; }
    }
    printf("p=%d C=%d s=%d restart=%d final_cost=%d best=%d\n",p,C,s,r,cost,best); fflush(stdout);
    if(cost==0){ printf("SET"); for(int i=0;i<s;i++) printf(" %d",S[i]); printf("\n"); fflush(stdout); return 0;}
  }
  return 1;
}
