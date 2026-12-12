#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned short u16;
int q,N,K,fr[4]; u16 *J,*LP;
int n, nl, lines[64][16], lsz[64];
int same[16][16]; // index of matroid line containing pair, -1 if none
int ord[16], pos[16]; // ord: placement order; pos[label]=point
long long cnt=0; int EXIST=0, stop=0;
int inline_tri(int a,int b,int c){ int l=same[a][b]; if(l<0) return 0; for(int i=0;i<lsz[l];i++) if(lines[l][i]==c) return 1; return 0;}
void rec(int k){
  if(k==n){cnt++; if(EXIST) stop=1; return;}
  int v=ord[k];
  // find constraining line: a matroid line through v with >=2 placed points
  int cand_line=-1;
  for(int i=0;i<k && cand_line<0;i++) for(int j=i+1;j<k;j++){ int a=ord[i],b=ord[j]; if(inline_tri(a,b,v)){ cand_line=J[pos[a]*N+pos[b]]; break;} }
  if(cand_line<0 && k==n-1){
    // count points off all lines through placed pairs (no constraint means v collinear with no placed pair)
    static int stamp[70000]; static int st=0; st++;
    int marked=0;
    for(int i=0;i<k;i++){int P=pos[ord[i]]; if(stamp[P]!=st){stamp[P]=st;marked++;}}
    for(int i=0;i<k;i++) for(int j=i+1;j<k;j++){ int L=J[pos[ord[i]]*N+pos[ord[j]]];
       for(int t=0;t<K;t++){int P=LP[L*K+t]; if(stamp[P]!=st){stamp[P]=st;marked++;}}}
    cnt += N-marked; if(EXIST && cnt>0) stop=1; return;
  }
  int ncand = cand_line>=0? K : N;
  for(int t=0;t<ncand;t++){
    int P = cand_line>=0? LP[cand_line*K+t] : t;
    int ok=1;
    for(int i=0;i<k&&ok;i++) if(pos[ord[i]]==P) ok=0;
    for(int i=0;i<k&&ok;i++) for(int j=i+1;j<k&&ok;j++){
      int a=ord[i],b=ord[j];
      int col = (J[pos[a]*N+pos[b]]==J[pos[a]*N+P]);
      if(col!=inline_tri(a,b,v)) ok=0;
    }
    if(ok){pos[v]=P; rec(k+1); if(stop) return;}
  }
}
int main(int argc,char**argv){ EXIST=(argc>2);
  FILE*f=fopen(argv[1],"rb"); fread(&q,4,1,f);fread(&N,4,1,f);fread(&K,4,1,f);fread(fr,4,4,f);
  J=malloc(2L*N*N); fread(J,2,(long)N*N,f); LP=malloc(2L*N*K); fread(LP,2,(long)N*K,f); fclose(f);
  // matroid from stdin: n nl then each line: size pts
  while(scanf("%d %d",&n,&nl)==2){
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)same[i][j]=-1;
    for(int l=0;l<nl;l++){scanf("%d",&lsz[l]); for(int i=0;i<lsz[l];i++)scanf("%d",&lines[l][i]);
      for(int i=0;i<lsz[l];i++)for(int j=0;j<lsz[l];j++) if(i!=j) same[lines[l][i]][lines[l][j]]=l;}
    int nfix; scanf("%d",&nfix); for(int i=0;i<n;i++) scanf("%d",&ord[i]);
    // first nfix points of ord are fixed to frame points (nfix=4 frame, or 3)
    for(int i=0;i<nfix;i++) pos[ord[i]]=fr[i];
    cnt=0; stop=0; rec(nfix); printf("%lld\n",cnt); fflush(stdout);
  }
}
