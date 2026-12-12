/* Simulated annealing on PG(2,p), p prime.
   mode B r : minimise #lines with load = 0 mod r   (B_r: 'no load divisible by r')
   mode C c : minimise #lines with load outside [1,c] (cap-c blocking set)
   usage: sa_modr p mode param seconds seed outfile
   Writes the best set (homogeneous coordinates) to outfile when cost 0 is reached. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
static int p, N, mode, par;
static int *PL;          /* PL[P*(p+1)+k] = k-th line through P */
static int *load; static char *in;
static inline int idx(int a,int b,int c){ /* normalised index */
  a%=p; b%=p; c%=p; if(a<0)a+=p; if(b<0)b+=p; if(c<0)c+=p;
  if(a){ int inv=1; while((a*inv)%p!=1) inv++; return ((b*inv)%p)*p+(c*inv)%p; }
  if(b){ int inv=1; while((b*inv)%p!=1) inv++; return p*p+(c*inv)%p; }
  return p*p+p; }
static void coords(int i,int*v){ if(i<p*p){v[0]=1;v[1]=i/p;v[2]=i%p;} else if(i<p*p+p){v[0]=0;v[1]=1;v[2]=i-p*p;} else {v[0]=0;v[1]=0;v[2]=1;} }
static inline int bad(int x){ if(mode=='B') return x%par==0; return x<1||x>par; }
static unsigned long long rs; static inline unsigned long long rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
int main(int argc,char**argv){
  p=atoi(argv[1]); mode=argv[2][0]; par=atoi(argv[3]); double secs=atof(argv[4]); rs=strtoull(argv[5],0,10)*2654435761ULL+1; char*out=argv[6];
  N=p*p+p+1; PL=malloc(sizeof(int)*N*(p+1)); int *cnt=calloc(N,sizeof(int));
  /* inverse table */
  int *invt=malloc(sizeof(int)*p); for(int x=1;x<p;x++){ for(int y=1;y<p;y++) if((x*y)%p==1){invt[x]=y;break;} }
  for(int L=0;L<N;L++){ int l[3]; coords(L,l);
    /* enumerate points on line l: solve l.x=0 */
    for(int Pi=0;Pi<N;Pi++){ int v[3]; coords(Pi,v); if((l[0]*v[0]+l[1]*v[1]+l[2]*v[2])%p==0){ PL[Pi*(p+1)+cnt[Pi]++]=L; } } }
  load=calloc(N,sizeof(int)); in=calloc(N,1);
  double target_density = 2.5/p;
  int cost=0; for(int L=0;L<N;L++) load[L]=0;
  for(int P=0;P<N;P++) if((rnd()%1000000)/1e6 < target_density){ in[P]=1; for(int k=0;k<=p;k++) load[PL[P*(p+1)+k]]++; }
  for(int L=0;L<N;L++) cost+=bad(load[L]);
  int best=cost; char*bestin=malloc(N); memcpy(bestin,in,N);
  clock_t t0=clock(); double T=2.0; long long it=0;
  while(1){
    if((it&1023)==0){ double el=(double)(clock()-t0)/CLOCKS_PER_SEC; if(el>secs||best==0) break; T=1.2*pow(0.02/1.2, fmod(el, secs/4)/(secs/4)); }
    it++;
    int P=rnd()%N; int d=in[P]?-1:1; int dc=0;
    for(int k=0;k<=p;k++){ int L=PL[P*(p+1)+k]; dc+=bad(load[L]+d)-bad(load[L]); }
    if(dc<=0 || (rnd()%1000000)/1e6 < exp(-dc/T)){
      in[P]^=1; for(int k=0;k<=p;k++) load[PL[P*(p+1)+k]]+=d; cost+=dc;
      if(cost<best){ best=cost; memcpy(bestin,in,N); }
    }
  }
  int sz=0; for(int P=0;P<N;P++) sz+=bestin[P];
  printf("p=%d mode=%c param=%d best_cost=%d |S|=%d iters=%lld\n",p,mode,par,best,sz,it);
  if(best==0){ FILE*f=fopen(out,"w"); fprintf(f,"# PG(2,%d) mode %c param %d\n",p,mode,par);
    for(int P=0;P<N;P++) if(bestin[P]){ int v[3]; coords(P,v); fprintf(f,"%d %d %d\n",v[0],v[1],v[2]); } fclose(f); }
  return 0; }
