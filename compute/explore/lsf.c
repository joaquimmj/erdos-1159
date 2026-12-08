// Weighted local search (PAWS-style line weighting + short tabu) for S in PG(2,p), p prime,
// with 1 <= |S ∩ L| <= C for every line L.
// usage: ./ls p C seconds seed [-i initfile] [-R restart_noimp] [-T tabu] [-P plateau%] [-S smooth%] [-W walk‰] [-o out]
// Cost of a line with count c: 1 if c==0, c-C if c>C, else 0; weighted by w_L >= 1.
// Moves: flip one point (add/remove). At a weighted local minimum, weights of violated lines += 1;
// with prob smooth% all weights > 1 are decremented instead (keeps weights bounded).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define MAXN 1200
#define MAXK 40
int p, C, N, K;                 // K = p+1 points per line
int pt[MAXN][3], onl[MAXN][MAXK], thr[MAXN][MAXK];
int cnt[MAXN], inS[MAXN], w[MAXN], init[MAXN], haveinit;
long long d[MAXN];              // weighted delta of flipping point j
int u[MAXN];                    // unweighted delta
long long tabu[MAXN];
short lineof[MAXN][MAXN];       // line through two distinct points
int bestS[MAXN]; int frz[MAXN];
static unsigned long long rs;
static inline unsigned rnd(void){ rs ^= rs<<13; rs ^= rs>>7; rs ^= rs<<17; return (unsigned)(rs>>11); }
static inline int pen(int c){ return c<1 ? 1-c : (c>C ? c-C : 0); }
// change of pen of a line with count c when one of its points flips (in -> -1, out -> +1)
static inline int dp(int c, int in){ return pen(c + (in?-1:1)) - pen(c); }

static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+1e-9*t.tv_nsec; }

// GF(q), q = p^e, elements 0..q-1 as base-p digit vectors of polynomials mod a primitive polynomial
int Q, E, P, ad[64][64], mu[64][64];
static void field(int q){
  Q=q; for(P=2; q%P; P++); E=0; for(int x=q;x>1;x/=P) E++;
  for(int a=0;a<q;a++)for(int b=0;b<q;b++){ int r=0,m=1; for(int x=a,y=b;x||y;x/=P,y/=P,m*=P) r+=((x%P+y%P)%P)*m; ad[a][b]=r; }
  // try monic f = x^E + (digits of c); accept if x generates a cyclic group of order q-1
  for(int c=0;c<q;c++){
    int dg[8],t[8]; for(int i=0,x=c;i<E;i++,x/=P) dg[i]=x%P;  // x^E = -sum dg[i] x^i
    // multiply-by-x table on digit vectors
    #define MULX(vin,vout) { int top=vin[E-1]; for(int i=E-1;i>0;i--) vout[i]=vin[i-1]; vout[0]=0; for(int i=0;i<E;i++) vout[i]=((vout[i]-top*dg[i])%P+P)%P; }
    int pw[64], cur[8]={0}; cur[0]=1; int ok=1, seen[64]={0};
    for(int k=0;k<q-1;k++){ int v=0,m=1; for(int i=0;i<E;i++,m*=P) v+=cur[i]*m; if(seen[v]||v==0){ok=0;break;} seen[v]=1; pw[k]=v; MULX(cur,t); memcpy(cur,t,sizeof t); }
    if(!ok) continue;
    int lg[64]; for(int k=0;k<q-1;k++) lg[pw[k]]=k;
    for(int a=0;a<q;a++)for(int b=0;b<q;b++) mu[a][b]= (a&&b)? pw[(lg[a]+lg[b])%(q-1)] : 0;
    return;
  }
  fprintf(stderr,"no primitive poly\n"); exit(1);
}
static int dot(const int*x,const int*y){ return ad[ad[mu[x[0]][y[0]]][mu[x[1]][y[1]]]][mu[x[2]][y[2]]]; }
static void build(void){
  field(p); N=0; K=p+1;
  for(int a=0;a<p;a++)for(int b=0;b<p;b++){pt[N][0]=a;pt[N][1]=b;pt[N][2]=1;N++;}
  for(int a=0;a<p;a++){pt[N][0]=a;pt[N][1]=1;pt[N][2]=0;N++;}
  pt[N][0]=1;pt[N][1]=0;pt[N][2]=0;N++;
  int no[MAXN]={0}, nt[MAXN]={0};
  for(int i=0;i<N;i++)for(int j=0;j<N;j++)
    if(dot(pt[i],pt[j])==0){ onl[i][no[i]++]=j; thr[j][nt[j]++]=i; }
  for(int i=0;i<N;i++) if(no[i]!=K||nt[i]!=K){ fprintf(stderr,"bad plane\n"); exit(1); }
  for(int L=0;L<N;L++) for(int a=0;a<K;a++) for(int b=0;b<K;b++) lineof[onl[L][a]][onl[L][b]]=L;
}

// index of the point proportional to (a,b,c) (field-element codes; for prime q ordinary integers mod q)
static int findpt(int a,int b,int c){
  int v[3]={((a%p)+p)%p,((b%p)+p)%p,((c%p)+p)%p};
  for(int j=0;j<N;j++) for(int l=1;l<p;l++) if(mu[l][pt[j][0]]==v[0]&&mu[l][pt[j][1]]==v[1]&&mu[l][pt[j][2]]==v[2]) return j;
  fprintf(stderr,"bad point %d %d %d\n",a,b,c); exit(1);
}

static void recompute(int *cost){
  memset(cnt,0,sizeof cnt);
  for(int j=0;j<N;j++) if(inS[j]) for(int k=0;k<K;k++) cnt[thr[j][k]]++;
  *cost=0; for(int i=0;i<N;i++) *cost+=pen(cnt[i]);
  for(int j=0;j<N;j++){ d[j]=0;u[j]=0; for(int k=0;k<K;k++){int L=thr[j][k]; int x=dp(cnt[L],inS[j]); d[j]+=(long long)w[L]*x; u[j]+=x;} }
}

static void flip(int j, int *cost){
  // remove old contributions of lines through j to all their points, flip, add back
  for(int k=0;k<K;k++){ int L=thr[j][k];
    for(int m=0;m<K;m++){ int q=onl[L][m]; int x=dp(cnt[L],inS[q]); d[q]-=(long long)w[L]*x; u[q]-=x; } }
  int dir=inS[j]?-1:1; inS[j]^=1;
  for(int k=0;k<K;k++){ int L=thr[j][k]; *cost-=pen(cnt[L]); cnt[L]+=dir; *cost+=pen(cnt[L]); }
  for(int k=0;k<K;k++){ int L=thr[j][k];
    for(int m=0;m<K;m++){ int q=onl[L][m]; int x=dp(cnt[L],inS[q]); d[q]+=(long long)w[L]*x; u[q]+=x; } }
}

static void addw(int L, int dw){
  w[L]+=dw;
  for(int m=0;m<K;m++){ int q=onl[L][m]; d[q]+=(long long)dw*dp(cnt[L],inS[q]); }
}

// -G: search only sets invariant under the collineation x -> Gx (cyclic group <G>); moves flip whole orbits
int G[9], useG, orbof[MAXN], nor, orep[MAXN], osz[MAXN], omem[MAXN][64], oml[MAXN][64], omk[MAXN][64], onm[MAXN];
static int apply(int j){ int v[3]; for(int r=0;r<3;r++){ v[r]=0; for(int c=0;c<3;c++) v[r]=ad[v[r]][mu[G[3*r+c]][pt[j][c]]]; }
  for(int k=0;k<N;k++) for(int l=1;l<p;l++) if(mu[l][pt[k][0]]==v[0]&&mu[l][pt[k][1]]==v[1]&&mu[l][pt[k][2]]==v[2]) return k; return -1; }
static void orbits(void){
  for(int j=0;j<N;j++) orbof[j]=-1; nor=0;
  for(int j=0;j<N;j++) if(orbof[j]<0){ int o=nor++; osz[o]=0; orep[o]=j; int k=j; do{ orbof[k]=o; omem[o][osz[o]++]=k; k=apply(k); if(k<0){fprintf(stderr,"singular G\n");exit(1);} }while(k!=j); }
  for(int o=0;o<nor;o++){ onm[o]=0; int seen[MAXN]={0};
    for(int a=0;a<osz[o];a++) for(int k=0;k<K;k++){ int L=thr[omem[o][a]][k]; seen[L]++; }
    for(int L=0;L<N;L++) if(seen[L]>=2){ oml[o][onm[o]]=L; omk[o][onm[o]]=seen[L]; onm[o]++; } }
}
// exact weighted / unweighted delta of flipping orbit o
static long long odelta(int o, int *ud){ int in=inS[orep[o]], dl=in?-1:1; long long t=0; int uu=0;
  for(int a=0;a<osz[o];a++){ t+=d[omem[o][a]]; uu+=u[omem[o][a]]; }
  for(int i=0;i<onm[o];i++){ int L=oml[o][i], k=omk[o][i], c=cnt[L]; int x=pen(c+k*dl)-pen(c)-k*(pen(c+dl)-pen(c)); t+=(long long)w[L]*x; uu+=x; }
  *ud=uu; return t; }

int main(int argc,char**argv){
  if(argc<5){ fprintf(stderr,"usage: ls p C seconds seed [opts]\n"); return 1; }
  p=atoi(argv[1]); C=atoi(argv[2]); double secs=atof(argv[3]); long long seed=atoll(argv[4]);
  rs=seed*2654435761ULL+88172645463325252ULL; for(int i=0;i<10;i++) rnd();
  const char *initf=0,*outf=0,*allf=0,*frzf=0; int allmax=4; long long Rno=2000000; int T=3, plateau=10, smooth=5, walk=1, M=0, sz0=0; double dens=2.0;
  for(int a=5;a<argc;a++){
    if(!strcmp(argv[a],"-i")) initf=argv[++a];
    else if(!strcmp(argv[a],"-o")) outf=argv[++a];
    else if(!strcmp(argv[a],"-A")){ allf=argv[++a]; allmax=atoi(argv[++a]); }  // append every restart best with cost <= allmax
    else if(!strcmp(argv[a],"-F")){ frzf=argv[++a]; }
    else if(!strcmp(argv[a],"-R")) Rno=atoll(argv[++a]);
    else if(!strcmp(argv[a],"-T")) T=atoi(argv[++a]);
    else if(!strcmp(argv[a],"-P")) plateau=atoi(argv[++a]);
    else if(!strcmp(argv[a],"-S")) smooth=atoi(argv[++a]);
    else if(!strcmp(argv[a],"-W")) walk=atoi(argv[++a]);
    else if(!strcmp(argv[a],"-D")) dens=atof(argv[++a]);
    else if(!strcmp(argv[a],"-M")) M=atoi(argv[++a]);
    else if(!strcmp(argv[a],"-G")){ useG=1; for(int i=0;i<9;i++) G[i]=atoi(argv[++a]); }
    else if(!strcmp(argv[a],"-s")) sz0=atoi(argv[++a]);   // swap mode: fixed size (0 = random in [lo,hi] window)
  }
  build();
  if(initf){
    FILE*fp=fopen(initf,"r"); char buf[256]; if(!fp){printf("cannot open %s\n",initf);return 1;}
    while(fgets(buf,sizeof buf,fp)){ int a,b,c; if(buf[0]=='#'||sscanf(buf,"%d %d %d",&a,&b,&c)!=3) continue; init[findpt(a,b,c)]=1; }
    fclose(fp); haveinit=1;
  }
  if(frzf){ FILE*fp=fopen(frzf,"r"); char buf[256]; int nf=0; while(fgets(buf,sizeof buf,fp)){ int a,b,c; if(buf[0]=='#'||sscanf(buf,"%d %d %d",&a,&b,&c)!=3) continue; frz[findpt(a,b,c)]=1; nf++; } fclose(fp); printf("frozen %d\n",nf); }
  if(useG){ orbits(); printf("G mode: %d orbits\n",nor); }
  double t0=now(); long long it=0; int gbest=1<<30, restarts=0; int hist[64]={0};
  while(now()-t0 < secs){
    for(int j=0;j<N;j++){ inS[j]= haveinit ? (init[j] ^ (rnd()%N < 3)) : ((rnd()%((p+1)*1000)) < (unsigned)(dens*1000)); tabu[j]=0; }
    if(useG) for(int j=0;j<N;j++) inS[j]=inS[orep[orbof[j]]];
    for(int j=0;j<N;j++) if(frz[j]) inS[j]=1;
    if(M==1){ // fixed size: sz0, or random in the counting window when sz0 = 0
      int target=sz0; if(!target){ int lo=N, hi=0; for(int x=1;x<N;x++){ long long v=(long long)x*x-(long long)x*(K-1+K*(C+1)-K)+0; (void)v; } 
        // window from sum (i-1)(C-i) t_i >= 0: x^2 - x(1+(C+1)(K)-K... ) computed generically below
        for(int x=1;x<N;x++){ long long sq=(long long)x*x+(long long)(K-1)*x, sl=(long long)K*x; if(-sq+(long long)(C+1)*sl-(long long)C*N>=0){ if(x<lo)lo=x; if(x>hi)hi=x; } }
        target=lo+rnd()%(hi-lo+1); }
      int c=0; for(int j=0;j<N;j++) c+=inS[j];
      while(c<target){ int j=rnd()%N; if(!inS[j]){inS[j]=1;c++;} }
      while(c>target){ int j=rnd()%N; if(inS[j]){inS[j]=0;c--;} }
    }
    for(int i=0;i<N;i++) w[i]=1;
    int cost; recompute(&cost);
    int best=cost; long long lastimp=0, s;
    for(s=0; cost>0 && s-lastimp<Rno; s++,it++){
      if((s&4095)==0 && now()-t0>=secs) break;
      int bj=-1; long long bd=1LL<<60; int nb=0;
      if(useG){
        int bo=-1; long long bd3=1LL<<60; int nb3=0;
        if(walk && (int)(rnd()%1000)<walk){ int L; do{ L=rnd()%N; }while(pen(cnt[L])==0);
          do{ bo=onl[L][rnd()%K]; }while(cnt[L]<1 ? inS[bo] : !inS[bo]); bo=orbof[bo];
          for(int a=0;a<osz[bo];a++) flip(omem[bo][a],&cost); tabu[bo]=s+T; }
        else { for(int o=0;o<nor;o++){ int ud; long long dl=odelta(o,&ud);
            if(tabu[o]>s && !(cost+ud<best)) continue;
            if(dl<bd3){bd3=dl;bo=o;nb3=1;} else if(dl==bd3 && rnd()%(++nb3)==0) bo=o; }
          if(bo>=0 && (bd3<0 || (bd3==0 && (int)(rnd()%100)<plateau))){ for(int a=0;a<osz[bo];a++) flip(omem[bo][a],&cost); tabu[bo]=s+T+(rnd()%(T+1)); }
          else if((int)(rnd()%100)<smooth){ for(int l=0;l<N;l++) if(w[l]>1) addw(l,-1); }
          else { for(int l=0;l<N;l++) if(pen(cnt[l])) addw(l,1); } }
      } else
      if(M==1){ // focused swap: fix a random violated line
        int L; do{ L=rnd()%N; }while(pen(cnt[L])==0);
        int bx=-1,by=-1; long long bd2=1LL<<60; int nb2=0;
        if(cnt[L]<1){ for(int a=0;a<K;a++){ int y=onl[L][a];
            for(int x=0;x<N;x++) if(inS[x]){ int l=lineof[x][y]; long long dl=d[x]+d[y]-(long long)w[l]*(dp(cnt[l],1)+dp(cnt[l],0));
              int ul=u[x]+u[y]-(dp(cnt[l],1)+dp(cnt[l],0));
              if((tabu[x]>s||tabu[y]>s) && !(cost+ul<best)) continue;
              if(dl<bd2){bd2=dl;bx=x;by=y;nb2=1;} else if(dl==bd2 && rnd()%(++nb2)==0){bx=x;by=y;} } } }
        else { for(int a=0;a<K;a++){ int x=onl[L][a]; if(!inS[x]) continue;
            for(int y=0;y<N;y++) if(!inS[y]){ int l=lineof[x][y]; long long dl=d[x]+d[y]-(long long)w[l]*(dp(cnt[l],1)+dp(cnt[l],0));
              int ul=u[x]+u[y]-(dp(cnt[l],1)+dp(cnt[l],0));
              if((tabu[x]>s||tabu[y]>s) && !(cost+ul<best)) continue;
              if(dl<bd2){bd2=dl;bx=x;by=y;nb2=1;} else if(dl==bd2 && rnd()%(++nb2)==0){bx=x;by=y;} } } }
        if(bx>=0 && (bd2<0 || (bd2==0 && (int)(rnd()%100)<plateau) || (int)(rnd()%1000)<walk)){
          flip(bx,&cost); flip(by,&cost); tabu[bx]=s+T+(rnd()%(T+1)); tabu[by]=s+T+(rnd()%(T+1)); }
        else if((int)(rnd()%100)<smooth){ for(int l=0;l<N;l++) if(w[l]>1) addw(l,-1); }
        else { for(int l=0;l<N;l++) if(pen(cnt[l])) addw(l,1); }
      } else
      if(walk && (int)(rnd()%1000)<walk){
        int L; do{ L=rnd()%N; }while(pen(cnt[L])==0);
        int tries=0; do{ bj=onl[L][rnd()%K]; tries++; }while((cnt[L]<1 ? inS[bj] : (!inS[bj]||frz[bj])) && tries<1000); if(tries>=1000) bj=-1;
        if(bj<0) continue;
        flip(bj,&cost); tabu[bj]=s+T;
      } else {
        for(int j=0;j<N;j++){
          if(frz[j]) continue;
          if(tabu[j]>s && !(cost+u[j]<best)) continue;
          if(d[j]<bd){bd=d[j];bj=j;nb=1;} else if(d[j]==bd && rnd()%(++nb)==0) bj=j;
        }
        if(bj>=0 && (bd<0 || (bd==0 && (int)(rnd()%100)<plateau))){ flip(bj,&cost); tabu[bj]=s+T+(rnd()%(T+1)); }
        else if((int)(rnd()%100)<smooth){ for(int L=0;L<N;L++) if(w[L]>1) addw(L,-1); }
        else { for(int L=0;L<N;L++) if(pen(cnt[L])) addw(L,1); }
      }
      if(cost<best){ best=cost; lastimp=s; memcpy(bestS,inS,sizeof inS); }
    }
    restarts++; hist[best<63?best:63]++;
    if(allf && best>0 && best<=allmax){ FILE*fa=fopen(allf,"a"); int sz=0; for(int j=0;j<N;j++) sz+=bestS[j];
      fprintf(fa,"# near miss: cost %d size %d seed %lld restart %d\n",best,sz,seed,restarts);
      for(int j=0;j<N;j++) if(bestS[j]) fprintf(fa,"%d %d %d\n",pt[j][0],pt[j][1],pt[j][2]); fprintf(fa,"#END\n"); fclose(fa); }
    if(best<gbest){ gbest=best; int sz=0; for(int j=0;j<N;j++) sz+=bestS[j];
      printf("t=%.1f restart=%d new best cost=%d (size %d)\n", now()-t0, restarts, best, sz); fflush(stdout);
      if(outf && best>0){ char fn[512]; snprintf(fn,sizeof fn,"%s.best",outf); FILE*fb=fopen(fn,"w");
        fprintf(fb,"# near miss: cost %d size %d seed %lld\n",best,sz,seed); for(int j=0;j<N;j++) if(bestS[j]) fprintf(fb,"%d %d %d\n",pt[j][0],pt[j][1],pt[j][2]); fclose(fb); } }
    if(cost==0){
      int sz=0,mx=0; for(int j=0;j<N;j++) sz+=inS[j];
      for(int i=0;i<N;i++){ if(cnt[i]<1||cnt[i]>C){printf("BUG\n");return 1;} if(cnt[i]>mx)mx=cnt[i]; }
      printf("FOUND p=%d C=%d size=%d maxline=%d steps=%lld time=%.2f restarts=%d\n",p,C,sz,mx,it,now()-t0,restarts);
      FILE*fo= outf? fopen(outf,"w") : stdout;
      fprintf(fo,"# PG(2,%d) cap-%d blocking set, size %d, from ls.c seed %lld\n",p,C,sz,seed);
      for(int j=0;j<N;j++) if(inS[j]) fprintf(fo,"%d %d %d\n",pt[j][0],pt[j][1],pt[j][2]);
      if(outf) fclose(fo);
      return 0;
    }
  }
  printf("NOTFOUND p=%d C=%d best_cost=%d steps=%lld time=%.1f restarts=%d hist:",p,C,gbest,it,now()-t0,restarts);
  for(int c=0;c<64;c++) if(hist[c]) printf(" %d:%d",c,hist[c]);
  printf("\n"); return 2;
}
