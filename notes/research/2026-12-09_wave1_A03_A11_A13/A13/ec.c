// local search for e_C(p): min #external lines of a set with all line loads <= C in PG(2,p), p prime
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
int p,N,C; int pts[2000][3]; int inc[2000][64]; // inc[pt][j] = line index
int linepts[2000][64];
int load[2000], inS[2000];
unsigned long long rs=88172645463325252ULL;
static inline unsigned long long rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
double ur(){return (rnd()>>11)*(1.0/9007199254740992.0);}
int main(int argc,char**argv){
  p=atoi(argv[1]); C=atoi(argv[2]); long iters=atol(argv[3]); int restarts=atoi(argv[4]); rs^=atoi(argv[5])*2654435761ULL;
  N=0;
  for(int a=0;a<p;a++)for(int b=0;b<p;b++){pts[N][0]=1;pts[N][1]=a;pts[N][2]=b;N++;}
  for(int b=0;b<p;b++){pts[N][0]=0;pts[N][1]=1;pts[N][2]=b;N++;}
  pts[N][0]=0;pts[N][1]=0;pts[N][2]=1;N++;
  int cnt[2000]; memset(cnt,0,sizeof cnt);
  for(int i=0;i<N;i++){int k=0;for(int l=0;l<N;l++){ if((pts[i][0]*pts[l][0]+pts[i][1]*pts[l][1]+pts[i][2]*pts[l][2])%p==0){inc[i][k++]=l; linepts[l][cnt[l]++]=i;}}}
  int best=1<<30;
  for(int r=0;r<restarts;r++){
    memset(load,0,sizeof load); memset(inS,0,sizeof inS);
    int ext=N; // external lines
    double T=1.0;
    int bestr=ext;
    for(long it=0;it<iters;it++){
      T=1.5*(1.0-(double)it/iters)+0.05;
      int x=rnd()%N;
      if(!inS[x]){
        // can add?
        int ok=1,gain=0; for(int j=0;j<=p;j++){int l=inc[x][j]; if(load[l]>=C){ok=0;break;} if(load[l]==0)gain++;}
        if(!ok){
          // try swap: remove one point from each full line through x? only if exactly one full line
          int full=-1,nf=0; for(int j=0;j<=p;j++){int l=inc[x][j]; if(load[l]>=C){nf++;full=l;}}
          if(nf!=1) continue;
          // pick random point y in S on full line
          int cand[64],nc=0; for(int j=0;j<=p;j++){int y=linepts[full][j]; if(inS[y])cand[nc++]=y;}
          int y=cand[rnd()%nc];
          // delta: remove y then add x
          int d=0; for(int j=0;j<=p;j++){int l=inc[y][j]; if(load[l]==1)d++;}
          for(int j=0;j<=p;j++){int l=inc[y][j]; load[l]--;}
          int d2=0,ok2=1; for(int j=0;j<=p;j++){int l=inc[x][j]; if(load[l]>=C)ok2=0; if(load[l]==0)d2++;}
          int delta=d-d2;
          if(ok2 && (delta<=0 || ur()<exp(-delta/T))){
            inS[y]=0; for(int j=0;j<=p;j++){int l=inc[x][j]; load[l]++;} inS[x]=1; ext+=delta;
          } else { for(int j=0;j<=p;j++){int l=inc[y][j]; load[l]++;} }
          continue;
        }
        for(int j=0;j<=p;j++)load[inc[x][j]]++; inS[x]=1; ext-=gain;
      } else {
        int loss=0; for(int j=0;j<=p;j++){int l=inc[x][j]; if(load[l]==1)loss++;}
        if(loss==0 || ur()<exp(-loss/T)){ for(int j=0;j<=p;j++)load[inc[x][j]]--; inS[x]=0; ext+=loss; }
      }
      if(ext<bestr){bestr=ext; if(bestr<best){best=bestr;
        if(argc>6){FILE*f=fopen(argv[6],"w"); for(int i=0;i<N;i++) if(inS[i]) fprintf(f,"%d %d %d\n",pts[i][0],pts[i][1],pts[i][2]); fclose(f);} }
        if(bestr==0) break; }
    }
  }
  printf("p=%d C=%d best_ext=%d\n",p,C,best);
}
