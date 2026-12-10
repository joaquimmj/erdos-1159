#include <stdio.h>
#include <stdlib.h>
int q,N,K,C=4; int L[100][12],PL[100][12],cnt[100]; int load[100],und[100],st[100],ss=0; long long tot=0; long long bys[100];
void set(int p,int v){st[p]=v; for(int j=0;j<K;j++){int l=PL[p][j]; und[l]--; if(v==1)load[l]++;} if(v==1)ss++;}
void uns(int p){int v=st[p]; st[p]=0; for(int j=0;j<K;j++){int l=PL[p][j]; und[l]++; if(v==1)load[l]--;} if(v==1)ss--;}
void dfs(int p){ while(p<N&&st[p])p++;
 if(p==N){ for(int l=0;l<N;l++) if(load[l]==0) return;
   for(int x=0;x<N;x++) if(st[x]==1){int t=0; for(int j=0;j<K;j++) if(load[PL[x][j]]==1)t=1; if(!t) return;}
   tot++; bys[ss]++; return; }
 int ok=1; for(int j=0;j<K;j++) if(load[PL[p][j]]>=C) ok=0;
 if(ok){set(p,1);dfs(p+1);uns(p);}
 ok=1; for(int j=0;j<K;j++){int l=PL[p][j]; if(load[l]==0&&und[l]==1) ok=0;}
 if(ok){set(p,2);dfs(p+1);uns(p);} }
int main(int c,char**a){ FILE*f=fopen(a[1],"r"); fscanf(f,"%d %d",&q,&N); K=q+1;
 for(int l=0;l<N;l++) for(int j=0;j<K;j++){int p; fscanf(f,"%d",&p); L[l][j]=p; PL[p][cnt[p]++]=l;}
 for(int l=0;l<N;l++){load[l]=0;und[l]=K;}
 FILE*g=fopen(a[2],"r"); for(int i=0;i<N;i++){int b; fscanf(g,"%d",&b); if(!b) set(i,2);} 
 for(int l=0;l<N;l++) if(und[l]==0){printf("missed\n");return 0;}
 dfs(0); printf("count %lld :",tot); for(int s=0;s<N;s++) if(bys[s]) printf(" [%d,%lld]",s,bys[s]); printf("\n"); }
