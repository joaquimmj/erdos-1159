// Search multiplicity vectors m in {0..Cm1}^p, sum = p+d, at least one zero,
// such that f(X)=prod (X-a)^{m_a} has zero coefficients in degrees d+2..p-1.
// Equivalent: reduced F(c)=prod_a (c-a)^{m_a} has degree <= d+1, i.e. sum_c F(c) c^j = 0, j=0..p-d-3.
// Symmetry: translate so m_0 is ... we fix m_0 = 0 (some zero exists, translation preserves property).
#include <stdio.h>
#include <stdlib.h>
int p,C,d; long long cnt=0; int m[64]; int pw[64][64]; int found=0;
int mod(long long x){x%=p; if(x<0)x+=p; return x;}
int check(){
  int F[64];
  for(int c=0;c<p;c++){ long long v=1; for(int a=0;a<p;a++){ if(m[a]){ int t=mod(c-a); if(t==0){v=0;break;} for(int k=0;k<m[a];k++) v=v*t%p; } } F[c]=v; }
  for(int j=0;j<=p-d-3;j++){ long long s=0; for(int c=0;c<p;c++) s+= (long long)F[c]*pw[c][j]; if(s%p) return 0; }
  // nonzero F
  for(int c=0;c<p;c++) if(F[c]) return 1; return 0;
}
void rec(int i,int rem){
  if(found>=3) return;
  if(i==p){ if(rem==0 && check()){ found++; printf("d=%d m=",d); for(int a=0;a<p;a++) printf("%d",m[a]); printf("\n"); } return; }
  if(rem > (p-i)*(C-1)) return;
  for(int v=0; v<=C-1 && v<=rem; v++){ if(i==0 && v!=0) break; m[i]=v; rec(i+1,rem-v);} m[i]=0;
}
int main(int argc,char**argv){ p=atoi(argv[1]); C=atoi(argv[2]);
  for(int c=0;c<p;c++){ pw[c][0]=1; for(int j=1;j<p;j++) pw[c][j]=pw[c][j-1]*c%p; }
  for(d=0; d<p-1; d++){ found=0; rec(0,p+d); if(found){ printf("p=%d C=%d minimal d=%d  (3p/2 bound d=(p-2)/2=%.1f)\n",p,C,d,(p-2)/2.0); return 0;} }
  printf("none\n"); }
