/* sr.c: skeleton + repair in the Singer model of PG(2,q): points Z_N, line j = D + j.
   point i lies on lines i - delta (delta in D).
 modes:
   sr Dfile skel d K seed secs outfile
      coset skeleton: S = T + (N/d)... H = subgroup of order d (= m Z_N, m = N/d); tabu over T in Z_m,
      hard cap K on every line, minimise number of empty lines. Writes point indices of the best state.
   sr Dfile repair inset K seed secs fixed outfile
      start from the points of inset (skeleton), target cap K; tabu over single-point flips;
      fixed=1: skeleton points may not be removed (pure repair); fixed=0: free (skeleton is a seed).
      cost = #empty lines + W * sum excess. Writes the best state (cost 0 = (1..K)-set).
   sr Dfile stats inset K
      loads histogram, number of empty lines, number of points whose pencil max <= K-2 ("slack"),
      slack points on empty lines, points covering >= 2 empty lines.
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static int N, k, *D;
static unsigned long long rs = 88172645463325252ULL;
static inline unsigned long long rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+1e-9*t.tv_nsec; }
static void readD(const char*f){ FILE*F=fopen(f,"r"); if(fscanf(F,"%d %d",&N,&k)!=2) exit(1); D=malloc(sizeof(int)*k);
  for(int i=0;i<k;i++) if(fscanf(F,"%d",&D[i])!=1) exit(1); fclose(F);}
static int *readset(const char*f,int*n){ FILE*F=fopen(f,"r"); int cap=1024,c=0,*a=malloc(sizeof(int)*cap),x; char buf[256];
  while(fgets(buf,256,F)){ if(buf[0]=='#') continue; if(sscanf(buf,"%d",&x)==1){ if(c==cap){cap*=2;a=realloc(a,sizeof(int)*cap);} a[c++]=x; } }
  fclose(F); *n=c; return a; }
static inline int md(long x,int m){ x%=m; return x<0?x+m:(int)x; }

/* ---------------- skeleton ---------------- */
static int skel(int d,int K,double secs,const char*out){
  if(N%d){fprintf(stderr,"d does not divide N\n");return 1;}
  int m=N/d; int *L=calloc(m,sizeof(int)); for(int i=0;i<k;i++) L[D[i]%m]++;
  int ns=0,*sv=malloc(sizeof(int)*k),*sw=malloc(sizeof(int)*k);
  for(int r=0;r<m;r++) if(L[r]){sv[ns]=r;sw[ns]=L[r];ns++;}
  int Lmax=0; for(int i=0;i<ns;i++) if(sw[i]>Lmax) Lmax=sw[i];
  if(Lmax>K){ printf("SKEL d %d m %d Lmax %d > K: impossible\n",d,m,Lmax); return 0; }
  int *in=calloc(m,sizeof(int)), *ld=calloc(m,sizeof(int)), *tabu=calloc(m,sizeof(int)), *best=calloc(m,sizeof(int));
  int nempty=m, bestempty=m+1; long it=0; double t0=now();
  int *emp=malloc(sizeof(int)*m),*pos=malloc(sizeof(int)*m); /* empty class list */
  for(int j=0;j<m;j++){emp[j]=j;pos[j]=j;}
  #define EADD(j) {pos[j]=nempty; emp[nempty++]=j;}
  #define EDEL(j) {int pj=pos[j]; int l=emp[--nempty]; emp[pj]=l; pos[l]=pj; pos[j]=-1;}
  /* class j load = sum_tau L(tau - j): point coset tau meets line class j in L(tau-j) per line */
  while(1){
    if(nempty<bestempty){ bestempty=nempty; memcpy(best,in,sizeof(int)*m); if(nempty==0) break; }
    if((it&255)==0 && now()-t0>secs) break;
    it++;
    int j0=emp[rnd()%nempty];
    /* candidates tau = j0 + s, s in supp */
    int bt=-1; long bsc=-1000000000;
    for(int a=0;a<ns;a++){ int tau=md(j0+sv[a],m); if(in[tau]) continue;
      int gain=0, viol=0;
      for(int b=0;b<ns;b++){ int j=md(tau-sv[b],m); if(ld[j]==0) gain++; if(ld[j]+sw[b]>K) viol+=ld[j]+sw[b]-K; }
      long sc=(long)gain*4-(long)viol*6 + (tabu[tau]>it? -1000000:0) + (long)(rnd()%3);
      if(sc>bsc){bsc=sc;bt=tau;} }
    if(bt<0) continue;
    in[bt]=1; tabu[bt]=it+5+rnd()%10;
    for(int b=0;b<ns;b++){ int j=md(bt-sv[b],m); if(ld[j]==0) EDEL(j); ld[j]+=sw[b]; }
    /* remove members contributing to overloaded classes */
    for(int b=0;b<ns;b++){ int j=md(bt-sv[b],m);
      while(ld[j]>K){ /* remove some tau' != bt in T with L(tau'-j)>0, least damage */
        int bu=-1; long bd=1000000000;
        for(int a=0;a<ns;a++){ int tu=md(j+sv[a],m); if(!in[tu]||tu==bt) continue;
          int loss=0; for(int c=0;c<ns;c++){ int jj=md(tu-sv[c],m); if(ld[jj]==sw[c]) loss++; }
          long sc=loss*4 + (long)(rnd()%3); if(sc<bd){bd=sc;bu=tu;} }
        if(bu<0) break;
        in[bu]=0; tabu[bu]=it+5+rnd()%10;
        for(int c=0;c<ns;c++){ int jj=md(bu-sv[c],m); ld[jj]-=sw[c]; if(ld[jj]==0) EADD(jj); }
      } }
  }
  int kk=0; for(int t=0;t<m;t++) kk+=best[t];
  printf("SKEL d %d m %d K %d cosets %d points %d empty_classes %d empty_lines %d iters %ld time %.1f\n",d,m,K,kk,kk*d,bestempty,bestempty*d,it,now()-t0);
  FILE*F=fopen(out,"w"); fprintf(F,"# coset skeleton d=%d m=%d K=%d empty_lines=%d\n",d,m,K,bestempty*d);
  for(int t=0;t<m;t++) if(best[t]) for(int h=0;h<d;h++) fprintf(F,"%d\n",t+h*m); fclose(F);
  return 0;
}

/* ---------------- repair ---------------- */
/* weighted min-conflicts (breakout): line weights w_j grow on lines that stay bad at local minima */
static int repair(const char*inset,int K,double secs,int fixed,const char*out){
  int n0,*s0=readset(inset,&n0);
  char *in=calloc(N,1), *sk=calloc(N,1); int *ld=calloc(N,sizeof(int)); long *tabu=calloc(N,sizeof(long));
  long *w=malloc(sizeof(long)*N); for(int j=0;j<N;j++) w[j]=1;
  for(int i=0;i<n0;i++){ in[s0[i]]=1; sk[s0[i]]=1; for(int a=0;a<k;a++) ld[md(s0[i]-D[a],N)]++; }
  int *bad=malloc(sizeof(int)*N),*pos=malloc(sizeof(int)*N),nb=0;
  for(int j=0;j<N;j++) pos[j]=-1;
  long cost=0;
  #define ISBAD(j) (ld[j]==0||ld[j]>K)
  #define LC(l) ((l)==0?1:((l)>K?(long)((l)-K):0))
  for(int j=0;j<N;j++){ cost+=LC(ld[j]); if(ISBAD(j)){pos[j]=nb;bad[nb++]=j;} }
  int e0=0,o0=0,mx0=0; for(int j=0;j<N;j++){ if(ld[j]==0)e0++; if(ld[j]>K)o0++; if(ld[j]>mx0)mx0=ld[j]; }
  printf("START n=%d empty=%d over=%d maxload=%d cost=%ld\n",n0,e0,o0,mx0,cost);
  char*best=malloc(N); memcpy(best,in,N); long bestcost=cost; int nin=n0, bestn=n0;
  long it=0; double t0=now();
  while(cost>0){
    if((it&63)==0 && now()-t0>secs) break;
    it++;
    int j0=bad[rnd()%nb];
    int bx=-1; long bd=1L<<60;
    int add = (ld[j0]==0);
    for(int a=0;a<k;a++){ int x=md(j0+D[a],N);
      if(add){ if(in[x]) continue; } else { if(!in[x]) continue; if(fixed&&sk[x]) continue; }
      int sg = add?1:-1; long dlt=0, dtrue=0;
      for(int b=0;b<k;b++){ int j=md(x-D[b],N); int l=ld[j]; long c=LC(l+sg)-LC(l); dlt+=w[j]*c; dtrue+=c; }
      if(tabu[x]>it && !(cost+dtrue<bestcost)) continue;
      dlt=dlt*16+(long)(rnd()%16);
      if(dlt<bd){bd=dlt;bx=x;} }
    if(bx<0) continue;
    if(bd>=0){ /* local minimum: bump weights of bad lines */
      for(int t=0;t<nb;t++) w[bad[t]]++;
      if(rnd()%4) continue; }
    int sgn = in[bx]? -1 : 1; in[bx]=!in[bx]; nin+=sgn; tabu[bx]=it+3+rnd()%8;
    for(int b=0;b<k;b++){ int j=md(bx-D[b],N); int l=ld[j]; int wasbad=ISBAD(j); cost-=LC(l); ld[j]=l+sgn; cost+=LC(ld[j]);
      int isb=ISBAD(j); if(wasbad&&!isb){ int pj=pos[j]; int q=bad[--nb]; bad[pj]=q; pos[q]=pj; pos[j]=-1; }
      else if(!wasbad&&isb){ pos[j]=nb; bad[nb++]=j; } }
    if(cost<bestcost){ bestcost=cost; memcpy(best,in,N); bestn=nin; }
  }
  int added=0,removed=0; for(int x=0;x<N;x++){ if(best[x]&&!sk[x]) added++; if(!best[x]&&sk[x]) removed++; }
  printf("REPAIR K %d fixed %d bestcost %ld size %d added %d removed %d iters %ld time %.1f\n",K,fixed,bestcost,bestn,added,removed,it,now()-t0);
  if(out){ FILE*F=fopen(out,"w"); fprintf(F,"# best state K=%d cost=%ld from %s fixed=%d added=%d removed=%d\n",K,bestcost,inset,fixed,added,removed);
    for(int x=0;x<N;x++) if(best[x]) fprintf(F,"%d\n",x); fclose(F); }
  return 0;
}

static int stats(const char*inset,int K){
  int n0,*s0=readset(inset,&n0); char*in=calloc(N,1); int*ld=calloc(N,sizeof(int));
  for(int i=0;i<n0;i++){ in[s0[i]]=1; for(int a=0;a<k;a++) ld[md(s0[i]-D[a],N)]++; }
  int hist[64]={0}; for(int j=0;j<N;j++) hist[ld[j]<63?ld[j]:63]++;
  printf("STATS n=%d hist:",n0); for(int t=0;t<64;t++) if(hist[t]) printf(" %d:%d",t,hist[t]); printf("\n");
  long slack=0, slackE=0, multi=0, onE=0; int mxcov=0;
  for(int x=0;x<N;x++){ if(in[x]) continue; int mx=0,cov=0; for(int b=0;b<k;b++){ int l=ld[md(x-D[b],N)]; if(l>mx)mx=l; if(l==0)cov++; }
    if(mx<=K-2) slack++; if(cov){ onE++; if(mx<=K-2) slackE++; } if(cov>=2) multi++; if(cov>mxcov) mxcov=cov; }
  printf("SLACK K %d slack_points %ld points_on_empty %ld slack_on_empty %ld cover>=2 %ld maxcover %d\n",K,slack,onE,slackE,multi,mxcov);
  return 0;
}


/* greedy truncation: remove points of S until every line has load <= F-1; prefers points on most hot lines,
   tie-break fewest load-1 lines (fewest new empty lines) */
static int trunc_(const char*inset,int F,const char*out){
  int n0,*s0=readset(inset,&n0); char*in=calloc(N,1); int*ld=calloc(N,sizeof(int));
  for(int i=0;i<n0;i++){ in[s0[i]]=1; for(int a=0;a<k;a++) ld[md(s0[i]-D[a],N)]++; }
  int removed=0;
  while(1){ int bx=-1; long bk=-1;
    for(int i=0;i<n0;i++){ int x=s0[i]; if(!in[x]) continue; int h=0,e=0;
      for(int a=0;a<k;a++){ int l=ld[md(x-D[a],N)]; if(l>=F) h++; if(l==1) e++; }
      if(h){ long key=(long)h*100000-e; if(key>bk){bk=key;bx=x;} } }
    if(bx<0) break; in[bx]=0; removed++; for(int a=0;a<k;a++) ld[md(bx-D[a],N)]--; }
  int e=0,mx=0,n=0; for(int j=0;j<N;j++){ if(!ld[j]) e++; if(ld[j]>mx) mx=ld[j]; } for(int x=0;x<N;x++) n+=in[x];
  printf("TRUNC F %d removed %d size %d empty %d maxload %d\n",F,removed,n,e,mx);
  FILE*Fo=fopen(out,"w"); fprintf(Fo,"# truncated %s: no line >= %d; removed %d empty %d\n",inset,F,removed,e);
  for(int x=0;x<N;x++) if(in[x]) fprintf(Fo,"%d\n",x); fclose(Fo); return 0; }

int main(int argc,char**argv){
  readD(argv[1]);
  if(!strcmp(argv[2],"skel")){ int d=atoi(argv[3]),K=atoi(argv[4]); rs^=(unsigned long long)atoi(argv[5])*0x9E3779B97F4A7C15ULL; for(int i=0;i<10;i++)rnd();
    return skel(d,K,atof(argv[6]),argv[7]); }
  if(!strcmp(argv[2],"repair")){ int K=atoi(argv[4]); rs^=(unsigned long long)atoi(argv[5])*0x9E3779B97F4A7C15ULL; for(int i=0;i<10;i++)rnd();
    return repair(argv[3],K,atof(argv[6]),atoi(argv[7]),argc>8?argv[8]:NULL); }
  if(!strcmp(argv[2],"trunc")) return trunc_(argv[3],atoi(argv[4]),argv[5]);
  if(!strcmp(argv[2],"stats")) return stats(argv[3],atoi(argv[4]));
  return 1;
}
