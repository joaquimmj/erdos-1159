// exhaustive 1-D search for K_r: T subset F_p^*, 1 in T (scaling), |T|=k, generic loads in [1,C]
// prints each generic-valid T (to be vertex-checked in python)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int p,r,C,k; int *N; long long cnt=0; int T[16];
long long pw(long long a,long long e){long long x=1;a%=p;while(e){if(e&1)x=x*a%p;a=a*a%p;e>>=1;}return x;}
void rec(int depth,int start,int *load){
  if(depth==k){ for(int g=1;g<p;g++) if(load[g]<1) return;
    cnt++; for(int i=0;i<k;i++) printf("%d ",T[i]); printf("\n"); return; }
  int *nl=malloc(sizeof(int)*p);
  for(int c=start;c<p;c++){
    int ok=1; for(int g=1;g<p;g++){int v=load[g]+N[(long long)c*g%p]; if(v>C){ok=0;break;} nl[g]=v;}
    if(!ok) continue;
    if(depth==k-1){ int full=1; for(int g=1;g<p;g++) if(nl[g]<1){full=0;break;} if(!full) continue; }
    T[depth]=c; rec(depth+1,c+1,nl);
  }
  free(nl);
}
int main(int a,char**v){p=atoi(v[1]);r=atoi(v[2]);C=atoi(v[3]);k=atoi(v[4]);
  N=calloc(p,sizeof(int)); for(int u=1;u<p-1;u++){long long w=(long long)(u+1)*pw(pw(u,r),p-2)%p;N[w]++;}
  int *load=calloc(p,sizeof(int)); T[0]=1; int *l1=calloc(p,sizeof(int));
  for(int g=1;g<p;g++){l1[g]=N[g]; if(l1[g]>C){printf("#trivial\n");return 0;}}
  if(k==1){for(int g=1;g<p;g++) if(l1[g]<1){fprintf(stderr,"cnt 0\n");return 0;} }
  rec(1,2,l1); fprintf(stderr,"cnt %lld\n",cnt); return 0;}
