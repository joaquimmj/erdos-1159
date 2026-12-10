// enumerate all point sets S of PG(2,q) with 1<=|S∩l|<=C for all lines, optionally containing a fixed frame
// output: per size s: count of all, count minimal, weighted sums 1/fr(S) (for frame mode)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 200
int q,N,C,K; // K = points per line
int lines[MAXN][16]; int plines[MAXN][16];
int load[MAXN], und[MAXN], st[MAXN]; // st: 0 undecided, 1 in, 2 out
double cntAll[MAXN], cntMin[MAXN], wAll[MAXN], wMin[MAXN];
long long nodes=0;
int ssize=0;
static double binom(int n,int k){ if(k<0||n<k) return 0; double r=1; for(int i=0;i<k;i++) r=r*(n-i)/(i+1); return r;}
void leaf(){
  int s=ssize;
  // minimality: each point in S has a tangent line (load 1)
  int minimal=1;
  for(int p=0;p<N && minimal;p++) if(st[p]==1){ int t=0; for(int j=0;j<K;j++) if(load[plines[p][j]]==1){t=1;break;} if(!t) minimal=0; }
  double bad=0; for(int l=0;l<N;l++){ int x=load[l]; bad+=binom(x,3)*(s-x)+binom(x,4);} 
  double fr=24.0*(binom(s,4)-bad);
  cntAll[s]+=1; wAll[s]+=1.0/fr; if(minimal){cntMin[s]+=1; wMin[s]+=1.0/fr;}
}
void setp(int p,int v){ st[p]=v; for(int j=0;j<K;j++){int l=plines[p][j]; und[l]--; if(v==1) load[l]++;} if(v==1) ssize++; }
void unsetp(int p){ int v=st[p]; st[p]=0; for(int j=0;j<K;j++){int l=plines[p][j]; und[l]++; if(v==1) load[l]--;} if(v==1) ssize--; }
int canin(int p){ for(int j=0;j<K;j++) if(load[plines[p][j]]>=C) return 0; return 1; }
int canout(int p){ for(int j=0;j<K;j++){int l=plines[p][j]; if(load[l]==0 && und[l]==1) return 0;} return 1; }
void dfs(){
  nodes++;
  // choose unblocked line with min undecided
  int best=-1,bu=1000;
  for(int l=0;l<N;l++) if(load[l]==0){ if(und[l]<bu){bu=und[l];best=l; if(bu<=1) break;} }
  int p=-1;
  if(best>=0){ if(bu==0) return; for(int j=0;j<K;j++){int x=lines[best][j]; if(st[x]==0){p=x;break;}} }
  else { for(int x=0;x<N;x++) if(st[x]==0){p=x;break;} if(p<0){ leaf(); return; } }
  if(canin(p)){ setp(p,1); dfs(); unsetp(p);} 
  if(canout(p)){ setp(p,2); dfs(); unsetp(p);} 
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); C=atoi(argv[2]); int nfix=argc-3;
  fscanf(f,"%d %d",&q,&N); K=q+1;
  int cnt[MAXN]={0};
  for(int l=0;l<N;l++) for(int j=0;j<K;j++){int p; fscanf(f,"%d",&p); lines[l][j]=p; plines[p][cnt[p]++]=l;}
  for(int l=0;l<N;l++){load[l]=0;und[l]=K;}
  {FILE*g=fopen(getenv("RFILE"),"r"); int b; for(int p=0;p<N;p++){fscanf(g,"%d",&b); if(!b) setp(p,2);} } for(int i=0;i<0;i++){ int p=atoi(argv[3+i]); if(!canin(p)){printf("bad fix\n");return 1;} setp(p,1);} 
  dfs();
  printf("# q=%d C=%d fix=%d nodes=%lld\n",q,C,nfix,nodes);
  for(int s=0;s<N;s++) if(cntAll[s]>0) printf("%d %.0f %.0f %.12g %.12g\n",s,cntAll[s],cntMin[s],wAll[s],wMin[s]);
  return 0;
}
