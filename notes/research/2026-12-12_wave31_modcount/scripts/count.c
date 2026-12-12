/* Exact count of (1..C)-sets of a plane given as incidence file.
   Input file: n, then n lines each: k followed by k point indices.
   Usage: count file C [orbitfile]
   orbitfile (optional): m blocks; then a point set is a union of blocks (for fixed-set counts).
   Prints total and histogram by |S|. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 200
int n, C, nl, lsz[MAXN], L[MAXN][MAXN];
int nb, bsz[MAXN*2], B[MAXN*2][MAXN];
/* per block: contribution to each line */
int bc[MAXN*2][MAXN];
/* per block: list of lines whose last block is this one */
int lastb[MAXN], nfin[MAXN*2], fin[MAXN*2][MAXN];
int load[MAXN];
long long hist[MAXN*MAXN+2]; long long total;
int size;
void dfs(int b){
  if(b==nb){ total++; hist[size]++; return; }
  for(int choice=1; choice>=0; choice--){
    int ok=1;
    if(choice){
      for(int l=0;l<nl;l++) if(bc[b][l]){ load[l]+=bc[b][l]; if(load[l]>C) ok=0; }
      size+=bsz[b];
    }
    if(ok) for(int t=0;t<nfin[b];t++) if(load[fin[b][t]]<1){ok=0;break;}
    if(ok) dfs(b+1);
    if(choice){ for(int l=0;l<nl;l++) load[l]-=bc[b][l]; size-=bsz[b]; }
  }
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); C=atoi(argv[2]);
  fscanf(f,"%d",&n); nl=n;
  for(int i=0;i<nl;i++){ fscanf(f,"%d",&lsz[i]); for(int j=0;j<lsz[i];j++) fscanf(f,"%d",&L[i][j]); }
  fclose(f);
  if(argc>3){ f=fopen(argv[3],"r"); fscanf(f,"%d",&nb);
    for(int b=0;b<nb;b++){ fscanf(f,"%d",&bsz[b]); for(int j=0;j<bsz[b];j++) fscanf(f,"%d",&B[b][j]); } fclose(f);
  } else { nb=n; for(int b=0;b<n;b++){bsz[b]=1;B[b][0]=b;} }
  int blockof[MAXN];
  for(int b=0;b<nb;b++) for(int j=0;j<bsz[b];j++) blockof[B[b][j]]=b;
  memset(bc,0,sizeof bc);
  for(int l=0;l<nl;l++){ int mx=-1; for(int j=0;j<lsz[l];j++){ int b=blockof[L[l][j]]; bc[b][l]++; if(b>mx) mx=b; } lastb[l]=mx; }
  for(int l=0;l<nl;l++){ int b=lastb[l]; fin[b][nfin[b]++]=l; }
  dfs(0);
  printf("total %lld\n", total);
  for(int s=0;s<=n;s++) if(hist[s]) printf("size %d %lld\n", s, hist[s]);
  return 0;
}
