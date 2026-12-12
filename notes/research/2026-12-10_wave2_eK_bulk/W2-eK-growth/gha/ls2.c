// Weighted tabu local search for e_K(PG(2,p)): minimize #empty lines subject to all loads <= K.
// usage: ls Dfile K steps seed [initfile]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int p,N,K,q1; static long WINC=100; static int *D,*LP,*PL,*load,*inS,*sc,*tabu; static long *wo;
static unsigned long long rs; static inline unsigned long long rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
// contribution of line l to flip-score of point y (score = change in objective if y flipped)
static inline long contrib(int l,int y){ int L=load[l];
  if(inS[y]){ long c=0; if(L==1) c+=1000; if(L>K) c-=wo[l]; return c; }
  else { long c=0; if(L==0) c-=1000; if(L>=K) c+=wo[l]; return c; } }
static void flip(int x){
  // remove old contributions of lines through x to all their points, change, re-add
  for(int i=0;i<q1;i++){int l=PL[x*q1+i]; for(int j=0;j<q1;j++){int y=LP[l*q1+j]; sc[y]-=contrib(l,y);} }
  inS[x]^=1; for(int i=0;i<q1;i++){int l=PL[x*q1+i]; load[l]+= inS[x]?1:-1;}
  for(int i=0;i<q1;i++){int l=PL[x*q1+i]; for(int j=0;j<q1;j++){int y=LP[l*q1+j]; sc[y]+=contrib(l,y);} }
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); fscanf(f,"%d %d",&p,&N); q1=p+1; D=malloc(sizeof(int)*q1); for(int i=0;i<q1;i++) fscanf(f,"%d",&D[i]); fclose(f);
  K=atoi(argv[2]); long steps=atol(argv[3]); rs=atoll(argv[4])*0x9E3779B97F4A7C15ULL+7;
  LP=malloc(sizeof(int)*N*q1); PL=malloc(sizeof(int)*N*q1); int*c=calloc(N,sizeof(int));
  for(int l=0;l<N;l++) for(int i=0;i<q1;i++){int x=(D[i]+l)%N; LP[l*q1+i]=x; PL[x*q1+c[x]++]=l;}
  load=calloc(N,sizeof(int)); inS=calloc(N,sizeof(int)); sc=calloc(N,sizeof(int)); tabu=calloc(N,sizeof(int)); wo=malloc(sizeof(long)*N);
  for(int l=0;l<N;l++) wo[l]=1000;
  for(int y=0;y<N;y++){ for(int i=0;i<q1;i++) sc[y]+=contrib(PL[y*q1+i],y);}  // all empty
  if(argc>5 && strcmp(argv[5],"-")){ FILE*g=fopen(argv[5],"r"); int x; while(fscanf(g,"%d",&x)==1) flip(x); fclose(g);}
  int best=N+1; int *bestS=calloc(N,sizeof(int)); int tenure=argc>6?atoi(argv[6]):10+N/50; if(argc>7) WINC=atol(argv[7]);
  long lastimp=0;
  { int over=0,emp=0; for(int l=0;l<N;l++){ if(load[l]>K) over=1; if(!load[l]) emp++; }
    if(!over){ best=emp; memcpy(bestS,inS,sizeof(int)*N); fprintf(stderr,"init best=%d\n",best);} }
  for(long it=1;it<=steps && best>0;it++){
    // pick best non-tabu flip (ties random)
    long bs=1L<<60; int bx=-1, nt=0;
    for(int y=0;y<N;y++){ if(tabu[y]>it) continue; long s=sc[y];
      if(s<bs){bs=s;bx=y;nt=1;} else if(s==bs){ nt++; if(rnd()%nt==0) bx=y; } }
    if(bs>=0){ // local min: bump weights of overloaded lines
      for(int l=0;l<N;l++) if(load[l]>K){ for(int j=0;j<q1;j++){int y=LP[l*q1+j]; sc[y]-=contrib(l,y);} wo[l]+=WINC; for(int j=0;j<q1;j++){int y=LP[l*q1+j]; sc[y]+=contrib(l,y);} }
    }
    flip(bx); tabu[bx]=it+tenure+(rnd()%tenure);
    // check feasibility
    int over=0,emp=0; 
    if(1){ for(int l=0;l<N;l++){ if(load[l]>K){over=1;break;} } }
    if(!over){ for(int l=0;l<N;l++) if(!load[l]) emp++; if(emp<best){best=emp; memcpy(bestS,inS,sizeof(int)*N); lastimp=it;
        fprintf(stderr,"it=%ld best=%d\n",it,best); if(best==0) break;} }
  }
  int s=0; for(int x=0;x<N;x++) s+=bestS[x];
  printf("p=%d K=%d best_empty=%d size=%d\n",p,K,best,s);
  char fn[128]; sprintf(fn,"ls_out/ls_p%d_K%d_s%s.txt",p,K,argv[4]); FILE*o=fopen(fn,"w"); for(int x=0;x<N;x++) if(bestS[x]) fprintf(o,"%d ",x); fprintf(o,"\n"); fclose(o);
}
