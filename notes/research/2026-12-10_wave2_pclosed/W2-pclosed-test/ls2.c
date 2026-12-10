// SA for blocking sets of PG(2,p) p prime: cost = W0*#uncovered + sum over lines max(0,load-C) + W2*max(0,s-smax)
// prints solutions with no uncovered lines, s<=smax, all loads<=C+1 and #(C+1)-lines <= K
// usage: ./ls2 p C smax K seconds seed maxout
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <math.h>
#include <string.h>
#define MAXN 1200
int p,C,N,smax,K; int onl[MAXN][40], thr[MAXN][40], cnt[MAXN], inS[MAXN];
static unsigned long long rs; static inline unsigned rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (unsigned)(rs>>11);}
int W0=3,W2=2;
int lc(int c){ return c==0?W0:(c>C?c-C:0); }
int main(int argc,char**argv){
  p=atoi(argv[1]);C=atoi(argv[2]);smax=atoi(argv[3]);K=atoi(argv[4]);double secs=atof(argv[5]);rs=atoll(argv[6])*2654435761ULL+7;int maxout=atoi(argv[7]);
  int pt[MAXN][3]; N=0;
  for(int a=0;a<p;a++)for(int b=0;b<p;b++){pt[N][0]=a;pt[N][1]=b;pt[N][2]=1;N++;}
  for(int a=0;a<p;a++){pt[N][0]=a;pt[N][1]=1;pt[N][2]=0;N++;} pt[N][0]=1;pt[N][1]=0;pt[N][2]=0;N++;
  int no[MAXN]={0},nt[MAXN]={0};
  for(int i=0;i<N;i++)for(int j=0;j<N;j++) if((pt[i][0]*pt[j][0]+pt[i][1]*pt[j][1]+pt[i][2]*pt[j][2])%p==0){onl[i][no[i]++]=j;thr[j][nt[j]++]=i;}
  clock_t t0=clock(); int nout=0;
  while((double)(clock()-t0)/CLOCKS_PER_SEC<secs && nout<maxout){
    memset(cnt,0,sizeof cnt); int s=0;
    for(int j=0;j<N;j++){ inS[j]=(rnd()%(p+1))<2; if(inS[j]){s++; for(int k=0;k<=p;k++)cnt[thr[j][k]]++;} }
    int cost=0; for(int i=0;i<N;i++) cost+=lc(cnt[i]); cost+= W2*(s>smax?s-smax:0);
    double T=2.0;
    for(long it=0; it<4000000; it++){
      int j=rnd()%N; int dl=0;
      int sg= inS[j]?-1:1;
      for(int k=0;k<=p;k++){int l=thr[j][k]; dl+=lc(cnt[l]+sg)-lc(cnt[l]);}
      int ns=s+sg; dl+= W2*((ns>smax?ns-smax:0)-(s>smax?s-smax:0));
      if(dl<=0 || (rnd()%100000)/100000.0 < exp(-dl/T)){
        inS[j]^=1; s=ns; cost+=dl; for(int k=0;k<=p;k++) cnt[thr[j][k]]+=sg;
      }
      if((it&1023)==0){ T*=0.995; if(T<0.05)T=0.05; }
      // check solution
      if(cost<=K && s<=smax){
        int ok=1,n5=0; for(int i=0;i<N;i++){ if(cnt[i]==0||cnt[i]>C+1){ok=0;break;} if(cnt[i]==C+1)n5++; }
        if(ok && n5<=K){
          printf("SOL s=%d n5=%d :",s,n5); for(int x=0;x<N;x++) if(inS[x]) printf(" %d",x); printf("\n"); fflush(stdout); nout++;
          break;
        }
      }
    }
  }
  return 0;
}
