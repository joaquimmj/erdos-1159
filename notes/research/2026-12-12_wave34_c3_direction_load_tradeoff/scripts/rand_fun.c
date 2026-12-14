/* Random functions (and random permutations) F_p -> F_p: joint distribution of cap (max load on a
   non-vertical line of the graph) and the number of bijective slopes.  Usage: rand_fun p N perm(0/1) seed */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static unsigned long long rs;
static unsigned rnd(void){ rs ^= rs<<13; rs ^= rs>>7; rs ^= rs<<17; return (unsigned)(rs>>11); }
int main(int argc,char**argv){
  int p=atoi(argv[1]); long N=atol(argv[2]); int perm=atoi(argv[3]); rs=88172645463325252ULL+atoll(argv[4]);
  static long tab[64][8]; memset(tab,0,sizeof tab); /* tab[cap][#bij capped at 7] */
  int f[1024], cnt[1024];
  for(long n=0;n<N;n++){
    if(perm){ for(int x=0;x<p;x++) f[x]=x; for(int x=p-1;x>0;x--){ int y=rnd()%(x+1); int t=f[x]; f[x]=f[y]; f[y]=t; } }
    else for(int x=0;x<p;x++) f[x]=rnd()%p;
    int cap=0, nb=0;
    for(int m=0;m<p;m++){ memset(cnt,0,sizeof(int)*p); int mx=0;
      for(int x=0;x<p;x++){ int b=((f[x]-m*x)%p+p)%p; if(++cnt[b]>mx) mx=cnt[b]; }
      if(mx>cap) cap=mx; if(mx==1) nb++; }
    tab[cap<63?cap:63][nb<7?nb:7]++;
  }
  printf("p=%d N=%ld %s: rows cap, columns #bij=0..7+\n", p, N, perm?"random permutations":"random functions");
  for(int c=0;c<64;c++){ long s=0; for(int j=0;j<8;j++) s+=tab[c][j]; if(!s) continue;
    printf("  cap=%2d:", c); for(int j=0;j<8;j++) printf(" %8ld", tab[c][j]); printf("\n"); }
  return 0;
}
