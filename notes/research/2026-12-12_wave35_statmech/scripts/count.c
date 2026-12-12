/* Exact n_s(C) = #{S subset of points : |S|=s, 1 <= |S cap L| <= C for all lines L} by DFS.
   usage: count planefile C [maxsec]   -> prints "s n_s" lines (n_s as unsigned 128 printed as double+exact u64) */
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
int N,q,C; int LP[800][40]; int PL[800][40]; int load[800], rem[800]; int order[800];
unsigned long long cnt[800]; double maxsec; clock_t t0; int aborted=0; long long nodes=0;
void dfs(int k,int s){
  if(k==N){cnt[s]++;return;}
  if(((++nodes)&0xfffff)==0 && (double)(clock()-t0)/CLOCKS_PER_SEC>maxsec){aborted=1;}
  if(aborted) return;
  int P=order[k]; int ok;
  /* choice 0 */
  ok=1; for(int j=0;j<=q;j++){int L=PL[P][j]; rem[L]--; if(rem[L]==0&&load[L]==0) ok=0;}
  if(ok) dfs(k+1,s);
  /* choice 1 */
  ok=1; for(int j=0;j<=q;j++){int L=PL[P][j]; load[L]++; if(load[L]>C) ok=0;}
  if(ok) dfs(k+1,s+1);
  for(int j=0;j<=q;j++){int L=PL[P][j]; load[L]--; rem[L]++;}
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); C=atoi(argv[2]); maxsec=argc>3?atof(argv[3]):1e9;
  fscanf(f,"%d %d",&q,&N); int deg[800]={0};
  for(int L=0;L<N;L++)for(int j=0;j<=q;j++){int P;fscanf(f,"%d",&P);LP[L][j]=P;PL[P][deg[P]++]=L;}
  /* order: points line by line through the pencil of point 0... simple: lines 0..N-1 sequentially */
  int used[800]={0},k=0; for(int L=0;L<N&&k<N;L++)for(int j=0;j<=q;j++){int P=LP[L][j]; if(!used[P]){used[P]=1;order[k++]=P;}}
  for(int L=0;L<N;L++){load[L]=0;rem[L]=q+1;}
  t0=clock(); dfs(0,0);
  printf("# q=%d C=%d aborted=%d nodes=%lld time=%.1f\n",q,C,aborted,nodes,(double)(clock()-t0)/CLOCKS_PER_SEC);
  for(int s=0;s<=N;s++) if(cnt[s]) printf("%d %llu\n",s,cnt[s]);
  return 0;
}
