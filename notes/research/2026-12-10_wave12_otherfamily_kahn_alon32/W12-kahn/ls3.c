// Weighted local search for [1,C]-transversals of an incidence structure built from PG(2,p) (p prime),
// optionally thinned: each incidence kept independently with prob rho (rho=1: the plane itself).
// usage: ./ls2 p C seconds seed rho [mode]
// mode 0: local search from ESS random start; prints best violation and time; exit 0 if solved.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
int p,C,N; int *lp,*lpo,*pl,*plo; // line->points CSR, point->lines CSR
static unsigned long long rs=88172645463325252ULL;
static inline unsigned long long rnd64(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static inline double urand(void){ return (rnd64()>>11)*(1.0/9007199254740992.0); }
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+1e-9*t.tv_nsec; }
static int pidx(long x,long y,long z){ // normalized index
  x%=p; y%=p; z%=p; if(x<0)x+=p; if(y<0)y+=p; if(z<0)z+=p;
  long inv;
  if(z){ inv=1; for(long e=p-2,b=z;e;e>>=1,b=b*b%p) if(e&1) inv=inv*b%p; return (int)((x*inv%p)*p + y*inv%p); }
  if(y){ inv=1; for(long e=p-2,b=y;e;e>>=1,b=b*b%p) if(e&1) inv=inv*b%p; return (int)((long)p*p + x*inv%p); }
  return p*p+p;
}
static void coords(int i,long*v){ if(i<p*p){v[0]=i/p;v[1]=i%p;v[2]=1;} else if(i<p*p+p){v[0]=i-p*p;v[1]=1;v[2]=0;} else {v[0]=1;v[1]=0;v[2]=0;} }
void build(double rho){
  N=p*p+p+1; int K=p+1;
  int *full=malloc(sizeof(int)*(long)N*K);
  for(int L=0;L<N;L++){ long a[3]; coords(L,a); // points (x,y,z) with a.x=0: find basis u,v
    long u[3],v[3]; // kernel basis
    if(a[2]){ u[0]=1;u[1]=0;u[2]=(p-a[0])%p; v[0]=0;v[1]=1;v[2]=(p-a[1])%p; // scale by a2: x a0 + y a1 + z a2 = 0 -> z = -(a0x+a1y)/a2
      long inv=1; for(long e=p-2,b=a[2];e;e>>=1,b=b*b%p) if(e&1) inv=inv*b%p; u[2]=u[2]*inv%p; v[2]=v[2]*inv%p; }
    else if(a[1]){ long inv=1; for(long e=p-2,b=a[1];e;e>>=1,b=b*b%p) if(e&1) inv=inv*b%p;
      u[0]=1;u[2]=0;u[1]=(p-a[0])%p*inv%p; v[0]=0;v[1]=0;v[2]=1; }
    else { u[0]=0;u[1]=1;u[2]=0; v[0]=0;v[1]=0;v[2]=1; }
    int c=0; full[(long)L*K+c++]=pidx(v[0],v[1],v[2]);
    for(long t=0;t<p;t++) full[(long)L*K+c++]=pidx(u[0]+t*v[0],u[1]+t*v[1],u[2]+t*v[2]);
  }
  lpo=malloc(sizeof(int)*(N+1)); lp=malloc(sizeof(int)*(long)N*K); long m=0;
  int *deg=calloc(N,sizeof(int));
  for(int L=0;L<N;L++){ lpo[L]=m; for(int k=0;k<K;k++){ int P=full[(long)L*K+k]; if(rho>=1.0||urand()<rho){ lp[m++]=P; deg[P]++; } } }
  lpo[N]=m;
  plo=malloc(sizeof(int)*(N+1)); pl=malloc(sizeof(int)*m); plo[0]=0; for(int i=0;i<N;i++) plo[i+1]=plo[i]+deg[i];
  int *fill=calloc(N,sizeof(int));
  for(int L=0;L<N;L++) for(long k=lpo[L];k<lpo[L+1];k++){ int P=lp[k]; pl[plo[P]+fill[P]++]=L; }
  free(full); free(deg); free(fill);
}
double SM=0.0; int *cnt,*inS,*w; long *d; // d[j] = weighted delta of flipping j
static inline int pen(int c){ return c<1?1-c:(c>C?c-C:0); }
int main(int argc,char**argv){
  p=atoi(argv[1]); C=atoi(argv[2]); double T=atof(argv[3]); rs^=atoll(argv[4])*2654435761ULL+1; double rho=atof(argv[5]);
  build(rho); if(argc>6) SM=atof(argv[6]);
  cnt=calloc(N,sizeof(int)); inS=calloc(N,sizeof(int)); w=malloc(sizeof(int)*N); d=calloc(N,sizeof(long));
  for(int i=0;i<N;i++) w[i]=1;
  // ESS start at density lam/(rho p), lam ~ (C+1)/2 loads
  double lam=0.5*(C+1); double dens=lam/(rho*p);
  for(int i=0;i<N;i++) if(urand()<dens){ inS[i]=1; for(int k=plo[i];k<plo[i+1];k++) cnt[pl[k]]++; }
  // compute d
  for(int j=0;j<N;j++){ long s=0; for(int k=plo[j];k<plo[j+1];k++){int L=pl[k]; int c=cnt[L]; s+= (long)w[L]*(pen(c+(inS[j]?-1:1))-pen(c)); } d[j]=s; }
  long viol=0; for(int L=0;L<N;L++) viol+=pen(cnt[L]);
  long best=viol; double t0=now(); long it=0; int *cand=malloc(sizeof(int)*N);
  int *tabu=calloc(N,sizeof(int));
  while(viol>0){
    if((it&1023)==0 && now()-t0>T) break;
    it++;
    // pick a random violated line, choose best flip among its points (min weighted delta), tie random; tabu
    int L; do{ L=rnd64()%N; } while(pen(cnt[L])==0);
    long bd=1L<<60; int nb=0;
    for(long k=lpo[L];k<lpo[L+1];k++){ int P=lp[k]; if(cnt[L]==0 && inS[P]) continue; if(cnt[L]>C && !inS[P]) continue;
      if(tabu[P]>it) continue; if(d[P]<bd){bd=d[P];nb=0;} if(d[P]==bd) cand[nb++]=P; }
    if(nb==0) continue;
    if(bd>=0){ // local min: bump weights of violated lines w.p. ; here just bump this line
      w[L]++; for(long k=lpo[L];k<lpo[L+1];k++){ int P=lp[k]; d[P]+= (pen(cnt[L]+(inS[P]?-1:1))-pen(cnt[L])); }
      if(urand()<SM){ for(int M=0;M<N;M++) if(w[M]>1) w[M]--; 
          for(int j=0;j<N;j++){ long s2=0; for(int k=plo[j];k<plo[j+1];k++){int M=pl[k]; int c=cnt[M]; s2+= (long)w[M]*(pen(c+(inS[j]?-1:1))-pen(c)); } d[j]=s2; } }
      if(urand()<0.3) continue;
    }
    int P=cand[rnd64()%nb];
    // flip P
    int add=!inS[P];
    for(int k=plo[P];k<plo[P+1];k++){ int M=pl[k]; int c=cnt[M]; int c2=c+(add?1:-1);
      viol+=pen(c2)-pen(c);
      // update deltas of all points on M
      for(long r=lpo[M];r<lpo[M+1];r++){ int Q=lp[r]; if(Q==P) continue;
        long old=pen(c+(inS[Q]?-1:1))-pen(c); long nw=pen(c2+(inS[Q]?-1:1))-pen(c2); d[Q]+= (long)w[M]*(nw-old); }
      cnt[M]=c2; }
    inS[P]=add; d[P]=-d[P]; tabu[P]=it+5;
    if(viol<best){best=viol;}
  }
  long sz=0; for(int i=0;i<N;i++) sz+=inS[i];
  // verify
  long v2=0; int mx=0; for(int L=0;L<N;L++){ int c=0; for(long k=lpo[L];k<lpo[L+1];k++) c+=inS[lp[k]]; v2+=pen(c); if(c>mx)mx=c; }
  printf("p=%d C=%d rho=%.2f solved=%d best=%ld final=%ld size=%ld time=%.1f it=%ld\n",p,C,rho,v2==0,best,v2,sz,now()-t0,it);
  if(v2==0){ char fn[64]; sprintf(fn,"sol_p%d_C%d_r%.2f.txt",p,C,rho); FILE*f=fopen(fn,"w"); for(int i=0;i<N;i++) if(inS[i]) fprintf(f,"%d\n",i); fclose(f);} 
  return v2==0?0:1;
}
