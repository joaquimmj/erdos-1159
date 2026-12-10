// anneal for cap-C blocking sets in PG(2,p), output minimal ones
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
int p,N,C; int pts[2000][3]; int L[2000][64]; int PL[2000][64];
int load[2000], in[2000];
unsigned long long rs=88172645463325252ULL;
static inline unsigned long long rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
double ur(){return (rnd()>>11)*(1.0/9007199254740992.0);}
int pen(int x){ if(x==0) return 3; if(x>C) return 2*(x-C); return 0;}
int main(int argc,char**argv){
 p=atoi(argv[1]); C=atoi(argv[2]); int nsol=atoi(argv[3]); rs^=atoll(argv[4])*2654435761ULL;
 int target = argc>5?atoi(argv[5]):0;
 N=0; for(int x=0;x<p;x++)for(int y=0;y<p;y++){pts[N][0]=x;pts[N][1]=y;pts[N][2]=1;N++;}
 for(int x=0;x<p;x++){pts[N][0]=x;pts[N][1]=1;pts[N][2]=0;N++;} pts[N][0]=1;pts[N][1]=0;pts[N][2]=0;N++;
 int cnt[2000]; memset(cnt,0,sizeof cnt);
 for(int l=0;l<N;l++){int k=0; for(int P=0;P<N;P++){ if((pts[l][0]*pts[P][0]+pts[l][1]*pts[P][1]+pts[l][2]*pts[P][2])%p==0){L[l][k++]=P; PL[P][cnt[P]++]=l;}}}
 int found=0;
 while(found<nsol){
  memset(load,0,sizeof load); memset(in,0,sizeof in);
  int s=0; double dens = 2.0/p;
  for(int P=0;P<N;P++) if(ur()<dens){in[P]=1;s++; for(int j=0;j<=p;j++) load[PL[P][j]]++;}
  int E=0; for(int l=0;l<N;l++) E+=pen(load[l]);
  double T=1.0; long it;
  for(it=0; it<4000000 && E>0; it++){
    int P=rnd()%N; int d=in[P]?-1:1; int dE=0;
    for(int j=0;j<=p;j++){int l=PL[P][j]; dE+=pen(load[l]+d)-pen(load[l]);}
    // size bias
    double bias = 0.0;
    if(dE<=0 || ur()<exp(-(dE)/T)){ in[P]^=1; s+=d; for(int j=0;j<=p;j++) load[PL[P][j]]+=d; E+=dE;}
    T*=0.9999995; if(T<0.15)T=0.15;
  }
  if(E>0) continue;
  // minimalize: random order remove points with no tangent
  int ord[2000]; for(int i=0;i<N;i++)ord[i]=i;
  for(int i=N-1;i>0;i--){int j=rnd()%(i+1);int t=ord[i];ord[i]=ord[j];ord[j]=t;}
  int changed=1; while(changed){changed=0; for(int i=0;i<N;i++){int P=ord[i]; if(!in[P])continue; int ok=1; for(int j=0;j<=p;j++) if(load[PL[P][j]]==1){ok=0;break;} if(ok){in[P]=0;s--;for(int j=0;j<=p;j++)load[PL[P][j]]--;changed=1;}}}
  if(target && s!=target) continue;
  printf("%d",s); for(int P=0;P<N;P++) if(in[P]) printf(" %d",P); printf("\n"); fflush(stdout); found++;
 }
}
