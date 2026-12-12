/* repair.c -- line loads of a point set in PG(2,p), p prime, and a
 * deterministic-plus-random-tiebreak "delete then greedy add" repair to a
 * blocking set with every line load <= K.
 *
 * stdin:  p K seed n   then n triples x y z (projective, any representative)
 * stdout: one line of key=value fields.
 *
 * Point index: affine (x,y,1) -> x*p+y ; (1,m,0) -> p*p+m ; (0,1,0) -> p*p+p.
 * Line index : y = m x + c -> m*p+c ; x = c -> p*p+c ; z = 0 -> p*p+p.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long p, N;
static int *load;      /* per line */
static char *in;       /* per point */
static unsigned long long rs;
static unsigned rnd(void){ rs ^= rs<<13; rs ^= rs>>7; rs ^= rs<<17; return (unsigned)(rs>>11); }

static long inv(long a){ long r=1,e=p-2; a%=p; if(a<0)a+=p; while(e){ if(e&1) r=r*a%p; a=a*a%p; e>>=1;} return r; }

/* lines through point P, written into buf (p+1 entries) */
static void lines_through(long P, long *buf){
  long i=0;
  if(P < p*p){ long x=P/p, y=P%p;
    for(long m=0;m<p;m++){ long c=((y-m*x)%p+p)%p; buf[i++]=m*p+c; }
    buf[i++]=p*p+x;
  } else if(P < p*p+p){ long m=P-p*p;
    for(long c=0;c<p;c++) buf[i++]=m*p+c;
    buf[i++]=p*p+p;
  } else { for(long c=0;c<p;c++) buf[i++]=p*p+c; buf[i++]=p*p+p; }
}
static void points_on(long L, long *buf){
  long i=0;
  if(L < p*p){ long m=L/p, c=L%p;
    for(long x=0;x<p;x++) buf[i++]=x*p+((m*x+c)%p);
    buf[i++]=p*p+m;
  } else if(L < p*p+p){ long c=L-p*p;
    for(long y=0;y<p;y++) buf[i++]=c*p+y;
    buf[i++]=p*p+p;
  } else { for(long m=0;m<=p;m++) buf[i++]=p*p+m; }
}

int main(void){
  long K, seed, n;
  if(scanf("%ld %ld %ld %ld",&p,&K,&seed,&n)!=4) return 1;
  rs = 88172645463325252ULL ^ (unsigned long long)seed*2654435761ULL;
  N = p*p+p+1;
  load = calloc(N,sizeof(int)); in = calloc(N,1);
  long *b1 = malloc((p+1)*sizeof(long)), *b2 = malloc((p+1)*sizeof(long));
  long s=0;
  for(long i=0;i<n;i++){ long x,y,z; if(scanf("%ld %ld %ld",&x,&y,&z)!=3) return 1;
    x=((x%p)+p)%p; y=((y%p)+p)%p; z=((z%p)+p)%p; long P;
    if(z){ long iz=inv(z); P=(x*iz%p)*p + y*iz%p; }
    else if(x){ long ix=inv(x); P=p*p + y*ix%p; }
    else if(y) P=p*p+p; else continue;
    if(!in[P]){ in[P]=1; s++; }
  }
  for(long P=0;P<N;P++) if(in[P]){ lines_through(P,b1); for(long j=0;j<=p;j++) load[b1[j]]++; }
  long cap0=0, unc0=0; for(long L=0;L<N;L++){ if(load[L]>cap0) cap0=load[L]; if(!load[L]) unc0++; }
  long s0=s;
  if(getenv("ONLYLOADS")){ long hist[64]={0}; for(long L=0;L<N;L++) if(load[L]<64) hist[load[L]]++;
    printf("LOADS p=%ld size=%ld cap=%ld uncovered=%ld fracunc=%.4e meanload=%.3f hist=",p,s,cap0,unc0,(double)unc0/N,(double)s*(p+1)/N);
    for(int t=0;t<=cap0&&t<64;t++) printf("%s%ld",t?",":"",hist[t]); printf("\n"); return 0; }
  /* deletion phase */
  long dels=0;
  for(long L=0;L<N;L++){
    while(load[L]>K){
      points_on(L,b1); long best=-1, bsc=-(1L<<60);
      for(long j=0;j<=p;j++){ long P=b1[j]; if(!in[P]) continue;
        lines_through(P,b2); long sc=0; for(long t=0;t<=p;t++){ if(load[b2[t]]>K) sc+=load[b2[t]]-K; if(load[b2[t]]==1) sc-=2; }
        sc = sc*64 + (rnd()&63);
        if(sc>bsc){bsc=sc;best=P;} }
      lines_through(best,b2); for(long t=0;t<=p;t++) load[b2[t]]--; in[best]=0; s--; dels++;
    }
  }
  if(getenv("FILL")){ /* random-order capped fill: add a point iff it meets an uncovered line and keeps all loads <= K */
    long *ord = malloc(N*sizeof(long)); for(long i=0;i<N;i++) ord[i]=i;
    for(long i=N-1;i>0;i--){ long j=rnd()%(i+1); long t=ord[i];ord[i]=ord[j];ord[j]=t; }
    long fadds=0;
    for(long i=0;i<N;i++){ long P=ord[i]; if(in[P]) continue; lines_through(P,b2); int ok=1, need=0;
      for(long t=0;t<=p;t++){ int l=load[b2[t]]; if(l>=K){ok=0;break;} if(!l) need=1; }
      if(ok&&need){ for(long t=0;t<=p;t++) load[b2[t]]++; in[P]=1; s++; fadds++; } }
    long cap=0, unc=0; for(long L=0;L<N;L++){ if(load[L]>cap) cap=load[L]; if(!load[L]) unc++; }
    printf("FILL p=%ld K=%ld seed=%ld size0=%ld cap0=%ld uncovered0=%ld dels=%ld adds=%ld size=%ld cap=%ld uncovered=%ld fracunc=%.3e\n",
      p,K,seed,s0,cap0,unc0,dels,fadds,s,cap,unc,(double)unc/N);
    return 0; }
  /* greedy add phase: process uncovered lines in random order */
  long *U = malloc(N*sizeof(long)); long nu=0;
  for(long L=0;L<N;L++) if(!load[L]) U[nu++]=L;
  for(long i=nu-1;i>0;i--){ long j=rnd()%(i+1); long t=U[i];U[i]=U[j];U[j]=t; }
  long adds=0, fail=0;
  for(long k=0;k<nu;k++){ long L=U[k]; if(load[L]) continue;
    points_on(L,b1); long best=-1, bsc=-1;
    for(long j=0;j<=p;j++){ long P=b1[j]; if(in[P]) continue;
      lines_through(P,b2); long sc=0, ok=1;
      for(long t=0;t<=p;t++){ int l=load[b2[t]]; if(l>=K){ok=0;break;} if(l==0) sc+=1; }
      if(!ok) continue; sc = sc*64 + (rnd()&63);
      if(sc>bsc){bsc=sc;best=P;} }
    if(best<0){ fail++; continue; }
    lines_through(best,b2); for(long t=0;t<=p;t++) load[b2[t]]++; in[best]=1; s++; adds++;
  }
  /* min-conflicts local search with a tabu list (point added at step t is not removed before t+tabu) */
  long iters = getenv("ITERS") ? atol(getenv("ITERS")) : 20*p;
  long *tabu = calloc(N,sizeof(long)); long it=0, nunc=0;
  for(long L=0;L<N;L++) if(!load[L]) nunc++;
  long *b3 = malloc((p+1)*sizeof(long));
  for(it=1; it<=iters && nunc>0; it++){
    long L; do { L = rnd()%N; } while(load[L]);   /* random uncovered line (rejection sampling) */
    points_on(L,b1); long best=-1, bsc=1L<<60;
    for(long j=0;j<=p;j++){ long P=b1[j]; if(in[P]) continue;
      lines_through(P,b2); long sc=0;
      for(long t=0;t<=p;t++){ int l=load[b2[t]]; if(l>=K) sc+=8; if(l==0) sc-=1; }
      sc = sc*64 + (rnd()&63); if(sc<bsc){bsc=sc;best=P;} }
    lines_through(best,b2); for(long t=0;t<=p;t++){ if(load[b2[t]]==0) nunc--; load[b2[t]]++; } in[best]=1; s++; tabu[best]=it+10;
    for(long t=0;t<=p;t++){ long M=b2[t];
      while(load[M]>K){
        points_on(M,b1); long bb=-1, bs=1L<<60;
        for(long j=0;j<=p;j++){ long Q=b1[j]; if(!in[Q] || Q==best || tabu[Q]>it) continue;
          lines_through(Q,b3); long sc=0; for(long u=0;u<=p;u++) if(load[b3[u]]==1) sc++;
          sc = sc*64 + (rnd()&63); if(sc<bs){bs=sc;bb=Q;} }
        if(bb<0){ for(long j=0;j<=p;j++){ long Q=b1[j]; if(in[Q] && Q!=best){bb=Q;break;} } }
        lines_through(bb,b3); for(long u=0;u<=p;u++){ load[b3[u]]--; if(load[b3[u]]==0) nunc++; } in[bb]=0; s--;
      }
    }
  }
  long cap=0, unc=0; long hist[64]={0};
  for(long L=0;L<N;L++){ if(load[L]>cap) cap=load[L]; if(!load[L]) unc++; if(load[L]<64) hist[load[L]]++; }
  printf("iters=%ld p=%ld K=%ld seed=%ld size0=%ld cap0=%ld uncovered0=%ld dels=%ld adds=%ld size=%ld cap=%ld uncovered=%ld ok=%d hist=",
    it-1,p,K,seed,s0,cap0,unc0,dels,adds,s,cap,unc,(unc==0&&cap<=K));
  for(int t=0;t<=cap && t<64;t++) printf("%s%ld",t?",":"",hist[t]);
  printf("\n");
  if(getenv("DUMP")){ FILE*f=fopen(getenv("DUMP"),"w"); for(long P=0;P<N;P++) if(in[P]){
      if(P<p*p) fprintf(f,"%ld %ld 1\n",P/p,P%p); else if(P<p*p+p) fprintf(f,"1 %ld 0\n",P-p*p); else fprintf(f,"0 1 0\n"); } fclose(f); }
  return 0;
}
