#include <stdio.h>
#include <stdlib.h>
int CAP=4,M,K,A[4096],sup[4096][128],ns[4096],load[4096],inX[4096],forb[4096],X[64];
long long nodes=0,sols=0;
/* line j gets A[(c-j) mod M] from coset c */
void dfs(int k){
  nodes++;
  int r=K-k, unc=0, best=-1, bc=1<<30;
  for(int j=0;j<M;j++) if(load[j]==0){
    unc++;
    int cnt=0;
    for(int t=0;t<ns[j];t++){int c=sup[j][t]; if(inX[c]||forb[c]) continue;
      int ok=1; for(int i=0;i<M;i++){ if(load[i]+A[((c-i)%M+M)%M]>CAP){ok=0;break;} }
      if(ok) cnt++; }
    if(cnt<bc){bc=cnt;best=j;}
    if(cnt==0) return;
  }
  if(unc==0){ if(r==0){ sols++; if(sols<=5){printf("SOL:");for(int i=0;i<k;i++)printf(" %d",X[i]);printf("\n");fflush(stdout);} } return; }
  if(r==0) return;
  if(unc> r*56+56) {} /* weak, skip */
  int j=best; int added[128],na=0;
  for(int t=0;t<ns[j];t++){int c=sup[j][t]; if(inX[c]||forb[c]) continue;
    int ok=1; for(int i=0;i<M;i++){ if(load[i]+A[((c-i)%M+M)%M]>CAP){ok=0;break;} }
    if(!ok) continue;
    inX[c]=1; X[k]=c; for(int i=0;i<M;i++) load[i]+=A[((c-i)%M+M)%M];
    dfs(k+1);
    for(int i=0;i<M;i++) load[i]-=A[((c-i)%M+M)%M]; inX[c]=0;
    forb[c]=1; added[na++]=c;
  }
  for(int t=0;t<na;t++) forb[added[t]]=0;
}
int main(int argc,char**argv){
  /* stdin: M K then A[0..M-1] */
  if(scanf("%d %d",&M,&K)!=2) return 1; if(argc>1) CAP=atoi(argv[1]);
  for(int i=0;i<M;i++) scanf("%d",&A[i]);
  for(int j=0;j<M;j++){ns[j]=0; for(int c=0;c<M;c++) if(A[((c-j)%M+M)%M]>0) sup[j][ns[j]++]=c;}
  /* fix coset 0 in X (translation symmetry) */
  inX[0]=1; X[0]=0; for(int i=0;i<M;i++) load[i]+=A[((0-i)%M+M)%M];
  dfs(1);
  printf("M=%d K=%d nodes=%lld sols=%lld\n",M,K,nodes,sols);
}
