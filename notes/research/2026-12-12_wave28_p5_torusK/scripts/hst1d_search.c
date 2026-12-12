// Exhaustive 1-D search for H_{s,t} = {diag(a^s, a^t, 1)} (gcd(s,t) = 1): T subset F_p^*, 1 in T (torus scaling),
// |T| = k, generic loads sum_{c in T} N(c*gamma) in [1, C] for every gamma in F_p^*.
// N(w) = #{a in F_p^* : w^u a^t - w^v a^s - 1 = 0}, s u - t v = 1 (memo, section 2).
// Generic validity is necessary for an H_{s,t}-invariant cap-C blocking set when C < (p-1)/max gcd (sides).
// Usage: hst1d_search p s t C k   -> prints every generic-valid T on stdout, the count on stderr.
#include <stdio.h>
#include <stdlib.h>
int p,s,t,C,k; int *N; long long cnt=0; int T[32];
long long pw(long long a,long long e){long long x=1;a%=p;if(a<0)a+=p;while(e){if(e&1)x=x*a%p;a=a*a%p;e>>=1;}return x;}
void rec(int depth,int start,int *load){
  if(depth==k){ cnt++; for(int i=0;i<k;i++) printf("%d ",T[i]); printf("\n"); return; }
  int *nl=malloc(sizeof(int)*p);
  for(int c=start;c<p;c++){
    int ok=1; for(int g=1;g<p;g++){int v=load[g]+N[(long long)c*g%p]; if(v>C){ok=0;break;} nl[g]=v;}
    if(!ok) continue;
    if(depth==k-1){ int full=1; for(int g=1;g<p;g++) if(nl[g]<1){full=0;break;} if(!full) continue; }
    T[depth]=c; rec(depth+1,c+1,nl);
  }
  free(nl);
}
int main(int a,char**v){p=atoi(v[1]);s=atoi(v[2]);t=atoi(v[3]);C=atoi(v[4]);k=atoi(v[5]);
  // extended gcd: s*u - t*v = 1
  long long u=0,vv=0; for(long long x=0;x<t;x++) if((s*x-1)%t==0){u=x;vv=(s*x-1)/t;break;}
  N=calloc(p,sizeof(int));
  for(int w=1;w<p;w++){ long long A=pw(w,u%(p-1)), B=pw(w,vv%(p-1)); int n=0;
    for(int x=1;x<p;x++){ long long val=(A*pw(x,t)-B*pw(x,s)-1)%p; if(val<0)val+=p; if(val==0) n++; } N[w]=n; }
  int *l1=calloc(p,sizeof(int)); T[0]=1;
  for(int g=1;g<p;g++){l1[g]=N[g]; if(l1[g]>C){fprintf(stderr,"cnt 0 (trivial)\n");return 0;}}
  if(k==1){ for(int g=1;g<p;g++) if(l1[g]<1){fprintf(stderr,"cnt 0\n");return 0;} cnt=1; fprintf(stderr,"cnt 1\n"); return 0;}
  rec(1,2,l1); fprintf(stderr,"cnt %lld\n",cnt); return 0;}
