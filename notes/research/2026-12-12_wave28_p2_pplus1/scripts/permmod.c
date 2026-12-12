/* per(A) mod small primes for the incidence matrix A of PG(2,p), p in {2,3,5} (Ryser + Gray code).
   Alon's permanent lemma: per(A) != 0 mod r  =>  some T has every load != 0 mod r  (B_r true).
   Contrapositive used in the memo: B_r false => per(A) = 0 mod r.
   usage: permmod p          output: per mod 2,3,5,7,11,13 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int pts[64][3], np;
static int nrm(int *v, int p){ for(int i=0;i<3;i++) if(v[i]%p){ int inv=1; while((v[i]*inv)%p!=1) inv++; for(int j=0;j<3;j++) v[j]=(v[j]*inv)%p; return 1;} return 0; }
int main(int argc,char**argv){
  int p=atoi(argv[1]);
  for(int a=0;a<p;a++)for(int b=0;b<p;b++)for(int c=0;c<p;c++){ int v[3]={a,b,c}; if(!nrm(v,p)) continue;
    int dup=0; for(int k=0;k<np;k++) if(!memcmp(pts[k],v,sizeof v)) dup=1; if(!dup){ memcpy(pts[np],v,sizeof v); np++; } }
  int n=np; int A[64][64];
  for(int i=0;i<n;i++)for(int j=0;j<n;j++) A[i][j]=((pts[i][0]*pts[j][0]+pts[i][1]*pts[j][1]+pts[i][2]*pts[j][2])%p)==0;
  int primes[6]={2,3,5,7,11,13}; int npr=6;
  /* per = (-1)^n sum_{S subset cols} (-1)^{|S|} prod_i rowsum_i(S) */
  int rs[64]; memset(rs,0,sizeof rs);
  int inv[6][16]; for(int k=0;k<npr;k++) for(int x=1;x<primes[k];x++){ int y=1; while((x*y)%primes[k]!=1) y++; inv[k][x]=y; }
  int zc[6], pr[6]; long long tot[6];
  for(int k=0;k<npr;k++){ zc[k]=n; pr[k]=1; tot[k]=0; }   /* all rowsums 0 initially */
  unsigned long long G=1ULL<<n; unsigned long long gray=0;
  for(unsigned long long it=1; it<G; it++){
    int j=__builtin_ctzll(it); gray^=(1ULL<<j); int d=(gray>>j&1)?1:-1;
    for(int i=0;i<n;i++) if(A[i][j]){
      int o=rs[i], nw=o+d; rs[i]=nw;
      for(int k=0;k<npr;k++){ int P=primes[k]; int om=o%P, nm=nw%P;
        if(om==0) zc[k]--; else pr[k]=pr[k]*inv[k][om]%P;
        if(nm==0) zc[k]++; else pr[k]=pr[k]*nm%P; }
    }
    int sz=__builtin_popcountll(gray);
    for(int k=0;k<npr;k++) if(zc[k]==0){ int P=primes[k]; tot[k]=(tot[k]+((sz&1)?P-pr[k]:pr[k]))%P; }
  }
  printf("PG(2,%d) n=%d per(A) mod:",p,n);
  for(int k=0;k<npr;k++){ int P=primes[k]; long long v=tot[k]; if(n&1) v=(P-v)%P; printf(" %d:%lld",P,v); }
  printf("\n"); return 0; }
