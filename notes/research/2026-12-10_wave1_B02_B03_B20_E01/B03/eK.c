// Estimate e_K(PG(2,p)) = min #empty lines of a point set with all line loads <= K.
// Hard-cap annealing with "add P on empty line, remove one point from each saturated line through P" exchanges.
// usage: eK p K iters seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int p,N,K;
static int *LP; // LP[l*(p+1)+i] point i on line l
static int *PL; // PL[P*(p+1)+i] line i through point P
static int *load,*inS;
static unsigned long long rs;
static inline unsigned long long rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static inline double urand(){return (rnd()>>11)*(1.0/9007199254740992.0);}
static int nrm(int*v){ // normalize triple mod p, return index
  int a=v[0],b=v[1],c=v[2];
  // index: (x,y,1)->x*p+y ; (x,1,0)->p*p+x ; (1,0,0)->p*p+p
  long inv;
  if(c%p){ inv=1; long b2=c, e=p-2; long r=1; while(e){ if(e&1) r=r*b2%p; b2=b2*b2%p; e>>=1;} inv=r;
    return (int)(((a*inv)%p)*p+((b*inv)%p)); }
  if(b%p){ long b2=b,e=p-2,r=1; while(e){ if(e&1) r=r*b2%p; b2=b2*b2%p; e>>=1;} inv=r; return p*p+(int)((a*inv)%p);}
  return p*p+p;
}
static void tri(int idx,int*v){ if(idx<p*p){v[0]=idx/p;v[1]=idx%p;v[2]=1;} else if(idx<p*p+p){v[0]=idx-p*p;v[1]=1;v[2]=0;} else {v[0]=1;v[1]=0;v[2]=0;} }
int main(int argc,char**argv){
  p=atoi(argv[1]);K=atoi(argv[2]);long iters=atol(argv[3]);rs=atoll(argv[4])*2654435761ULL+1;
  double T0=argc>5?atof(argv[5]):1.0, T1=argc>6?atof(argv[6]):0.05;
  N=p*p+p+1;
  LP=malloc(sizeof(int)*N*(p+1));PL=malloc(sizeof(int)*N*(p+1));
  int *cnt=calloc(N,sizeof(int));
  for(int l=0;l<N;l++){int u[3];tri(l,u);int k=0;
    for(int P=0;P<N;P++){int v[3];tri(P,v);if((u[0]*v[0]+u[1]*v[1]+u[2]*v[2])%p==0){LP[l*(p+1)+k++]=P;PL[P*(p+1)+cnt[P]++]=l;}}
    if(k!=p+1){fprintf(stderr,"bad\n");return 1;}}
  load=calloc(N,sizeof(int));inS=calloc(N,sizeof(int));
  int empty=N; int best=N;
  int *rem=malloc(sizeof(int)*(p+2)); int *bestS=calloc(N,sizeof(int));
  int *elist=malloc(sizeof(int)*N);
  for(long it=0;it<iters;it++){
    double T=T0*pow(T1/T0,(double)it/iters);
    // pick random empty line by rejection
    int l; int tries=0;
    if(empty==0) break;
    do{ l=rnd()%N; tries++; if(tries>50*N/empty+100){ int m=0; for(int x=0;x<N;x++) if(!load[x]) elist[m++]=x; l=elist[rnd()%m]; break;} }while(load[l]);
    int P=LP[l*(p+1)+rnd()%(p+1)];
    // choose removals
    int nr=0;
    for(int i=0;i<=p;i++){int m=PL[P*(p+1)+i]; if(load[m]>=K){ // choose random S point on m
        int pts[64]; int c=0; for(int j=0;j<=p;j++){int Q=LP[m*(p+1)+j]; if(inS[Q]) pts[c++]=Q;}
        rem[nr++]=pts[rnd()%c]; }}
    // apply
    int d=0;
    for(int r=0;r<nr;r++){int R=rem[r]; inS[R]=0; for(int i=0;i<=p;i++){int m=PL[R*(p+1)+i]; load[m]--; if(load[m]==0) d++;}}
    inS[P]=1; for(int i=0;i<=p;i++){int m=PL[P*(p+1)+i]; if(load[m]==0) d--; load[m]++;}
    if(d<=0 || urand()<exp(-d/T)){ empty+=d; if(empty<best){best=empty; memcpy(bestS,inS,sizeof(int)*N);} }
    else { // revert
      inS[P]=0; for(int i=0;i<=p;i++){int m=PL[P*(p+1)+i]; load[m]--;}
      for(int r=nr-1;r>=0;r--){int R=rem[r]; inS[R]=1; for(int i=0;i<=p;i++){int m=PL[R*(p+1)+i]; load[m]++;}}
    }
    // occasionally a pure deletion move of a point on no load-1 line is free; skip
  }
  int s=0; for(int x=0;x<N;x++) s+=bestS[x];
  printf("p=%d K=%d best_empty=%d size=%d\n",p,K,best,s);
  // dump best set
  char fn[64]; sprintf(fn,"set_p%d_K%d_s%s.txt",p,K,argv[4]); FILE*f=fopen(fn,"w"); for(int x=0;x<N;x++) if(bestS[x]) fprintf(f,"%d\n",x); fclose(f);
  return 0;
}
