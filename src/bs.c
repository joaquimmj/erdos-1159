// Local search for S in PG(2,p), p prime, with 1 <= |S ∩ L| <= C for every line L.
// usage: ./bs p C seconds seed [initfile]
// initfile: points "a b c" (lines starting with # ignored); every restart starts from it plus a few random flips
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <string.h>

#define MAXN 1200
int p, C, N;
int pt[MAXN][3];
int onl[MAXN][40];   // points on line i
int thr[MAXN][40];   // lines through point j
int cnt[MAXN], inS[MAXN], init[MAXN], haveinit=0;

static unsigned long long rs;
static inline unsigned rnd(void){ rs ^= rs<<13; rs ^= rs>>7; rs ^= rs<<17; return (unsigned)(rs>>11); }

int pen(int c){ if(c<1) return 1-c; if(c>C) return c-C; return 0; }

int main(int argc,char**argv){
  p=atoi(argv[1]); C=atoi(argv[2]); double secs=atof(argv[3]); rs=atoll(argv[4])*2654435761ULL+1;
  N=0;
  for(int a=0;a<p;a++)for(int b=0;b<p;b++){pt[N][0]=a;pt[N][1]=b;pt[N][2]=1;N++;}
  for(int a=0;a<p;a++){pt[N][0]=a;pt[N][1]=1;pt[N][2]=0;N++;}
  pt[N][0]=1;pt[N][1]=0;pt[N][2]=0;N++;
  int no[MAXN]={0}, nt[MAXN]={0};
  for(int i=0;i<N;i++)for(int j=0;j<N;j++){
    int d=(pt[i][0]*pt[j][0]+pt[i][1]*pt[j][1]+pt[i][2]*pt[j][2])%p;
    if(d==0){ onl[i][no[i]++]=j; thr[j][nt[j]++]=i; }
  }
  if(argc>5){
    FILE*fp=fopen(argv[5],"r"); char buf[256];
    if(!fp){printf("cannot open %s\n",argv[5]);return 1;}
    while(fgets(buf,sizeof buf,fp)){
      int a,b,c; if(buf[0]=='#'||sscanf(buf,"%d %d %d",&a,&b,&c)!=3) continue;
      int v[3]={((a%p)+p)%p,((b%p)+p)%p,((c%p)+p)%p}, inv=0;
      for(int i=0;i<3&&!inv;i++) if(v[i]) for(int x=1;x<p;x++) if(v[i]*x%p==1){inv=x;break;}
      for(int i=0;i<3;i++) v[i]=v[i]*inv%p;
      for(int j=0;j<N;j++) if(pt[j][0]==v[0]&&pt[j][1]==v[1]&&pt[j][2]==v[2]) init[j]=1;
    }
    fclose(fp); haveinit=1;
  }
  clock_t t0=clock(); long long it=0; int best=1<<30;
  while((double)(clock()-t0)/CLOCKS_PER_SEC < secs){
    // random init with density ~ 2.5/(p+1)
    memset(cnt,0,sizeof cnt);
    for(int j=0;j<N;j++){
      inS[j]= haveinit ? (init[j] ^ (rnd()%N<3)) : ((rnd()%(p+1))<2);
      if(inS[j]) for(int k=0;k<p+1;k++) cnt[thr[j][k]]++; }
    int cost=0; for(int i=0;i<N;i++) cost+=pen(cnt[i]);
    for(long long s=0;s<2000000 && cost>0;s++,it++){
      // pick a random violated line
      int L; do{ L=rnd()%N; }while(pen(cnt[L])==0);
      int bj=-1,bd=1<<30;
      if(rnd()%100<15){ bj=onl[L][rnd()%(p+1)]; }
      else for(int k=0;k<p+1;k++){
        int j=onl[L][k];
        if((cnt[L]<1 && inS[j]) || (cnt[L]>C && !inS[j])) continue;
        int dlt=0, dir=inS[j]?-1:1;
        for(int m=0;m<p+1;m++){ int l=thr[j][m]; dlt+=pen(cnt[l]+dir)-pen(cnt[l]); }
        if(dlt<bd || (dlt==bd && rnd()&1)){bd=dlt;bj=j;}
      }
      int dir=inS[bj]?-1:1; inS[bj]^=1;
      for(int m=0;m<p+1;m++){ int l=thr[bj][m]; cost-=pen(cnt[l]); cnt[l]+=dir; cost+=pen(cnt[l]); }
      if(cost<best) best=cost;
    }
    if(cost==0){
      int sz=0,mx=0; for(int j=0;j<N;j++) sz+=inS[j];
      for(int i=0;i<N;i++){ if(cnt[i]<1||cnt[i]>C){printf("BUG\n");return 1;} if(cnt[i]>mx)mx=cnt[i]; }
      printf("FOUND p=%d C=%d size=%d maxline=%d steps=%lld\nS:",p,C,sz,mx,it);
      for(int j=0;j<N;j++) if(inS[j]) printf(" (%d,%d,%d)",pt[j][0],pt[j][1],pt[j][2]);
      printf("\n"); return 0;
    }
  }
  printf("NOTFOUND p=%d C=%d best_cost=%d steps=%lld\n",p,C,best,it); return 0;
}
