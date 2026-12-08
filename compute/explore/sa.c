// Simulated annealing for S in PG(2,13) with 1 <= |S ∩ L| <= 4 for every line, fixed |S| = s, swap moves.
// usage: ./sa s seconds seed [T0 T1 sweeps_per_run] [-A file maxcost]
// cost = sum_L pen(cnt_L), pen(0)=1, pen(c>4)=c-4. Incremental: da[j] = delta of adding j (j not in S),
// dr[j] = delta of removing j (j in S). Swap (x out, y in): dr[x]+da[y]+corr(line xy).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define p 13
#define N 183
#define K 14
int pt[N][3], onl[N][K], thr[N][K], lineof[N][N], cnt[N], inS[N], d[N], Sl[N], pos[N], ns, Ol[N], opos[N], no;
static unsigned long long rs;
static inline unsigned long long rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static inline double urand(void){ return (rnd()>>11)*(1.0/9007199254740992.0); }
static inline int pen(int c){ return c<1?1:(c>4?c-4:0); }
static inline int dp(int c,int in){ return pen(c+(in?-1:1))-pen(c); }
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+1e-9*t.tv_nsec; }
static void build(void){ int n=0;
  for(int a=0;a<p;a++)for(int b=0;b<p;b++){pt[n][0]=a;pt[n][1]=b;pt[n][2]=1;n++;}
  for(int a=0;a<p;a++){pt[n][0]=a;pt[n][1]=1;pt[n][2]=0;n++;} pt[n][0]=1;pt[n][1]=0;pt[n][2]=0;
  int no_[N]={0},nt[N]={0};
  for(int i=0;i<N;i++)for(int j=0;j<N;j++) if((pt[i][0]*pt[j][0]+pt[i][1]*pt[j][1]+pt[i][2]*pt[j][2])%p==0){onl[i][no_[i]++]=j;thr[j][nt[j]++]=i;}
  for(int L=0;L<N;L++)for(int a=0;a<K;a++)for(int b=0;b<K;b++) lineof[onl[L][a]][onl[L][b]]=L; }
static int cost;
static void flip(int j){
  for(int k=0;k<K;k++){int L=thr[j][k]; for(int m=0;m<K;m++){int q=onl[L][m]; d[q]-=dp(cnt[L],inS[q]);}}
  int dir=inS[j]?-1:1;
  if(inS[j]){ int i=pos[j]; Sl[i]=Sl[--ns]; pos[Sl[i]]=i; Ol[no]=j; opos[j]=no++; }
  else { int i=opos[j]; Ol[i]=Ol[--no]; opos[Ol[i]]=i; Sl[ns]=j; pos[j]=ns++; }
  inS[j]^=1;
  for(int k=0;k<K;k++){int L=thr[j][k]; cost-=pen(cnt[L]); cnt[L]+=dir; cost+=pen(cnt[L]);}
  for(int k=0;k<K;k++){int L=thr[j][k]; for(int m=0;m<K;m++){int q=onl[L][m]; d[q]+=dp(cnt[L],inS[q]);}}
}
static inline int swapdelta(int x,int y){ // x in S removed, y added
  int L=lineof[x][y], c=cnt[L];
  // d[x] includes dp(c,1) for L, d[y] includes dp(c,0); true joint change on L is pen(c)-pen(c)=0
  return d[x]+d[y]-dp(c,1)-dp(c,0);
}
int main(int argc,char**argv){
  int s=atoi(argv[1]); double secs=atof(argv[2]); rs=atoll(argv[3])*0x9E3779B97F4A7C15ULL+1; for(int i=0;i<20;i++)rnd();
  double T0=argc>4?atof(argv[4]):2.0, T1=argc>5?atof(argv[5]):0.05; double sweeps=argc>6?atof(argv[6]):2e7;
  const char*allf=0; int allmax=4;
  for(int a=7;a<argc;a++) if(!strcmp(argv[a],"-A")){allf=argv[++a]; allmax=atoi(argv[++a]);}
  build(); double t0=now(); int gbest=1<<30; long runs=0; int hist[64]={0};
  while(now()-t0<secs){
    memset(inS,0,sizeof inS); memset(cnt,0,sizeof cnt); ns=0; no=0;
    for(int j=0;j<N;j++){Ol[no]=j;opos[j]=no++;}
    cost=0; for(int L=0;L<N;L++) cost+=pen(0);
    for(int j=0;j<N;j++){ d[j]=0; for(int k=0;k<K;k++) d[j]+=dp(0,0); }
    while(ns<s){ int j=Ol[rnd()%no]; flip(j); }
    int best=cost; int bestS[N]; memcpy(bestS,inS,sizeof inS);
    long iters=(long)sweeps;
    for(long it=0; it<iters && cost>0; it++){
      double T=T0*pow(T1/T0,(double)it/iters);
      int x,y;
      if(rnd()%2){ // focused: pick a violated line
        int L; do{L=rnd()%N;}while(!pen(cnt[L]));
        if(cnt[L]==0){ y=onl[L][rnd()%K]; x=Sl[rnd()%ns]; }
        else { do{ x=onl[L][rnd()%K]; }while(!inS[x]); y=Ol[rnd()%no]; }
      } else { x=Sl[rnd()%ns]; y=Ol[rnd()%no]; }
      int dl=swapdelta(x,y);
      if(dl<=0 || urand()<exp(-dl/T)){ flip(x); flip(y);
        if(cost<best){best=cost; memcpy(bestS,inS,sizeof inS);} }
    }
    runs++; hist[best<63?best:63]++;
    if(allf && best<=allmax && best>0){ FILE*f=fopen(allf,"a"); fprintf(f,"# near miss: cost %d size %d sa\n",best,s);
      for(int j=0;j<N;j++) if(bestS[j]) fprintf(f,"%d %d %d\n",pt[j][0],pt[j][1],pt[j][2]); fprintf(f,"#END\n"); fclose(f); }
    if(best<gbest){ gbest=best; printf("t=%.0f run=%ld best=%d\n",now()-t0,runs,best); fflush(stdout); }
    if(best==0){ printf("FOUND\n"); FILE*f=fopen("FOUND_sa.txt","a"); for(int j=0;j<N;j++) if(bestS[j]) fprintf(f,"%d %d %d\n",pt[j][0],pt[j][1],pt[j][2]); fclose(f); return 0; }
  }
  printf("done runs=%ld best=%d hist:",runs,gbest); for(int c=0;c<64;c++) if(hist[c]) printf(" %d:%d",c,hist[c]); printf("\n");
}
