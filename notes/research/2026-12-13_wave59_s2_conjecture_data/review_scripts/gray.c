// Independent Gray-code enumeration of all subsets of PG(2,q), q in {2,3,4,5}.
// Outputs n[s][maxload] for subsets with every line load >= 1 (blocking); from it n_s(C) = sum_{maxload<=C}.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int q,N; int add_t[8][8], mul_t[8][8];
int pts[64][3]; int lines_of_pt[64][8]; int deg;
int main(int argc,char**argv){
  q=atoi(argv[1]);
  // field
  if(q==4){ // GF(4) = {0,1,a,a+1} with a^2=a+1, encode bits
    for(int x=0;x<4;x++)for(int y=0;y<4;y++){ add_t[x][y]=x^y;
      // poly mult mod x^2+x+1
      int r=0; for(int i=0;i<2;i++) if(y>>i&1) r^= x<<i; if(r&4) r^=7; mul_t[x][y]=r; }
  } else { for(int x=0;x<q;x++)for(int y=0;y<q;y++){add_t[x][y]=(x+y)%q; mul_t[x][y]=(x*y)%q;} }
  // normalized points
  N=0; for(int a=0;a<q;a++)for(int b=0;b<q;b++){pts[N][0]=a;pts[N][1]=b;pts[N][2]=1;N++;}
  for(int a=0;a<q;a++){pts[N][0]=a;pts[N][1]=1;pts[N][2]=0;N++;} pts[N][0]=1;pts[N][1]=0;pts[N][2]=0;N++;
  // lines = same coords as dual points; incidence: dot product 0
  int cnt[64]; memset(cnt,0,sizeof cnt);
  for(int P=0;P<N;P++){ int d=0; for(int L=0;L<N;L++){ int s=0; for(int i=0;i<3;i++) s=add_t[s][mul_t[pts[P][i]][pts[L][i]]]; if(s==0) lines_of_pt[P][d++]=L;} deg=d; if(d!=q+1){printf("bad deg\n");return 1;} }
  // gray code
  static long long hist[64][8]; memset(hist,0,sizeof hist);
  int load[64]; memset(load,0,sizeof load); int lc[16]; memset(lc,0,sizeof lc); lc[0]=N; // lc[m] = #lines with load m
  int size=0; unsigned long long total=1ULL<<N; unsigned long long g=0;
  for(unsigned long long i=1;i<=total;i++){
    // state g (subset) evaluate
    if(lc[0]==0){ int mx=q+1; while(lc[mx]==0) mx--; hist[size][mx]++; }
    if(i==total) break;
    int b=__builtin_ctzll(i); g^=1ULL<<b; int on=(g>>b)&1;
    for(int j=0;j<=q;j++){int L=lines_of_pt[b][j]; lc[load[L]]--; load[L]+= on?1:-1; lc[load[L]]++;}
    size+= on?1:-1;
  }
  for(int C=2;C<=q+1;C++){ long long tot=0; printf("q=%d C=%d:",q,C); for(int s=0;s<=N;s++){ long long v=0; for(int m=1;m<=C;m++) v+=hist[s][m]; if(v){printf(" %d:%lld",s,v); tot+=v;} } printf(" TOTAL=%lld\n",tot);}
  return 0;
}
