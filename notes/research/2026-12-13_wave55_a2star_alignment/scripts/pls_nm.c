/* W55 copy of wave-52 pls.c; only change: the final state is always written (near-miss output). */
/* pls: plain (no symmetry) weighted local search for S in PG(2,p), p prime, 1 <= |S n L| <= C.
   usage: pls p C seconds seed initfile outfile
   initfile: points "x y z" (may be empty). Output: points of a solution (only written if found).
   Cost of a line with count c: pen(c) = 1 if c == 0, c - C if c > C, else 0; weighted by w_L >= 1.
   Step: choose a random violated line L. If L is empty, candidates = points of L (add);
   if overfull, candidates = points of S on L (remove). Take the non-tabu candidate with the smallest
   weighted delta (ties random). If it improves the weighted cost, flip it; otherwise w_L += 1 and
   (header of the first version; the search loop actually used is the src/ls.c-style plain mode documented
   at the loop below). Optional argv[7]: file of forbidden points (never added; used to force the search
   away from the seed witness). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
typedef long long ll;
static int p, C, N, K;
static int *LP;   /* LP[l*K + j] = j-th point of line l */
static int *PL;   /* PL[i*K + j] = j-th line through point i */
static int *cnt, *inS, *w, *ud; static ll *sc; static ll *tabu;
static int *vio, *vpos, nv = 0; static ll cost = 0;
static unsigned long long rs;
static inline unsigned long long rnd(void){ rs ^= rs<<13; rs ^= rs>>7; rs ^= rs<<17; return rs; }
static inline int pen(int c){ return c < 1 ? 1 : (c > C ? c - C : 0); }
static inline int dp(int c, int in){ return pen(c + (in ? -1 : 1)) - pen(c); }
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9*t.tv_nsec; }
static int inv_[2000];
static int idx(int a, int b, int c){ /* normalised index as in pgcore.index_of */
  a %= p; b %= p; c %= p; if(a<0)a+=p; if(b<0)b+=p; if(c<0)c+=p;
  if(a){ int s = inv_[a]; return (int)(((ll)b*s % p) * p + (ll)c*s % p); }
  if(b){ int s = inv_[b]; return p*p + (int)((ll)c*s % p); }
  return p*p + p;
}
static void coords(int i, int *v){
  if(i < p*p){ v[0]=1; v[1]=i/p; v[2]=i%p; }
  else if(i < p*p+p){ v[0]=0; v[1]=1; v[2]=i-p*p; }
  else { v[0]=0; v[1]=0; v[2]=1; }
}
static void vadd(int l){ vpos[l] = nv; vio[nv++] = l; }
static void vdel(int l){ int k = vpos[l], m = vio[--nv]; vio[k] = m; vpos[m] = k; vpos[l] = -1; }
static void flip(int i){
  int in = inS[i];
  for(int a = 0; a < K; a++){
    int l = PL[i*K + a]; int c = cnt[l]; int c2 = c + (in ? -1 : 1);
    int *pts = LP + (ll)l*K;
    for(int b = 0; b < K; b++){ int x = pts[b]; int inx = inS[x];
      int d_old = dp(c, inx);
      int d_new = (x == i) ? dp(c2, !inx) : dp(c2, inx);
      sc[x] += (ll)w[l] * (d_new - d_old); ud[x] += d_new - d_old; }
    cost += pen(c2) - pen(c);
    if(pen(c) && !pen(c2)) vdel(l); else if(!pen(c) && pen(c2)) vadd(l);
    cnt[l] = c2;
  }
  inS[i] = !in;
}
int main(int argc, char **argv){
  if(argc < 7){ fprintf(stderr, "usage\n"); return 1; }
  p = atoi(argv[1]); C = atoi(argv[2]); double secs = atof(argv[3]); rs = strtoull(argv[4], 0, 10)*2654435761ULL + 12345;
  N = p*p + p + 1; K = p + 1;
  for(int a = 1; a < p; a++){ ll r = 1, b = a, e = p - 2; while(e){ if(e&1) r = r*b%p; b = b*b%p; e >>= 1; } inv_[a] = (int)r; }
  LP = malloc(sizeof(int)*(ll)N*K); PL = malloc(sizeof(int)*(ll)N*K); int *deg = calloc(N, sizeof(int));
  for(int l = 0; l < N; l++){ int L[3]; coords(l, L);
    /* basis u, v of {x : L.x = 0} */
    int u[3], v[3];
    if(L[0]){ int s = inv_[L[0]]; u[0] = (int)((ll)(p - L[1]) * s % p); u[1] = 1; u[2] = 0; v[0] = (int)((ll)(p - L[2]) * s % p); v[1] = 0; v[2] = 1; }
    else if(L[1]){ int s = inv_[L[1]]; u[0] = 1; u[1] = 0; u[2] = 0; v[0] = 0; v[1] = (int)((ll)(p - L[2]) * s % p); v[2] = 1; }
    else { u[0] = 1; u[1] = 0; u[2] = 0; v[0] = 0; v[1] = 1; v[2] = 0; }
    int k = 0; LP[(ll)l*K + k++] = idx(u[0], u[1], u[2]);
    for(int t = 0; t < p; t++) LP[(ll)l*K + k++] = idx(v[0] + t*u[0], v[1] + t*u[1], v[2] + t*u[2]);
    for(int j = 0; j < K; j++){ int x = LP[(ll)l*K + j]; PL[(ll)x*K + deg[x]++] = l; }
  }
  for(int i = 0; i < N; i++) if(deg[i] != K){ fprintf(stderr, "incidence error\n"); return 2; }
  cnt = calloc(N, sizeof(int)); inS = calloc(N, sizeof(int)); w = malloc(sizeof(int)*N); sc = calloc(N, sizeof(ll)); ud = calloc(N, sizeof(int));
  tabu = calloc(N, sizeof(ll)); vio = malloc(sizeof(int)*N); vpos = malloc(sizeof(int)*N);
  for(int l = 0; l < N; l++){ w[l] = 1; vpos[l] = -1; }
  FILE *f = fopen(argv[5], "r"); int a, b, c;
  if(f){ while(fscanf(f, "%d %d %d", &a, &b, &c) == 3){ int i = idx(a, b, c); if(!inS[i]){ inS[i] = 1; for(int j = 0; j < K; j++) cnt[PL[(ll)i*K + j]]++; } } fclose(f); }
  static char forb_[40000]; int nforb = 0;
  if(argc > 7){ FILE *g = fopen(argv[7], "r"); if(g){ while(fscanf(g, "%d %d %d", &a, &b, &c) == 3){ int i = idx(a, b, c); if(!forb_[i]){ forb_[i] = 1; nforb++; } } fclose(g); } }
  for(int i = 0; i < N; i++) if(forb_[i] && inS[i]){ inS[i] = 0; for(int j = 0; j < K; j++) cnt[PL[(ll)i*K + j]]--; }
  for(int l = 0; l < N; l++){ cost += pen(cnt[l]); if(pen(cnt[l])) vadd(l); }
  for(int i = 0; i < N; i++){ ll s = 0; int uu = 0; for(int j = 0; j < K; j++){ int l = PL[(ll)i*K + j]; s += (ll)w[l]*dp(cnt[l], inS[i]); uu += dp(cnt[l], inS[i]); } sc[i] = s; ud[i] = uu; }
  ll it = 0; int T = 3; double t0 = now(); ll start_cost = cost; ll best = cost;
  /* src/ls.c-style plain mode: best weighted move over all points (tabu with aspiration on the exact cost);
     plateau moves with prob 10%; otherwise smooth weights (5%) or bump the weights of all violated lines. */
  while(nv > 0){
    if((it & 255) == 0 && now() - t0 > secs) break;
    it++;
    if(rnd() % 1000 < 1){ int l = vio[rnd() % nv]; int *pts = LP + (ll)l*K; int x;
      int tries = 0; do { x = pts[rnd() % K]; tries++; } while((cnt[l] < 1 ? (inS[x] || forb_[x]) : !inS[x]) && tries < 10000);
      if(tries >= 10000) continue;
      flip(x); tabu[x] = it + T; }
    else {
      ll bd = (ll)1 << 60; int bj = -1, nb = 0;
      for(int j = 0; j < N; j++){
        if(forb_[j]) continue;
        if(tabu[j] > it && !(cost + ud[j] < best)) continue;
        if(sc[j] < bd){ bd = sc[j]; bj = j; nb = 1; } else if(sc[j] == bd && rnd() % (++nb) == 0) bj = j; }
      if(bj >= 0 && (bd < 0 || (bd == 0 && rnd() % 100 < 10))){ flip(bj); tabu[bj] = it + T + rnd() % (T + 1); }
      else if(rnd() % 100 < 5){ for(int l = 0; l < N; l++) if(w[l] > 1){ w[l]--; int *pts = LP + (ll)l*K; for(int m = 0; m < K; m++){ int x = pts[m]; sc[x] -= dp(cnt[l], inS[x]); } } }
      else { for(int k = 0; k < nv; k++){ int l = vio[k]; w[l]++; int *pts = LP + (ll)l*K; for(int m = 0; m < K; m++){ int x = pts[m]; sc[x] += dp(cnt[l], inS[x]); } } }
    }
    if(cost < best) best = cost;
  }
  int s = 0; for(int i = 0; i < N; i++) s += inS[i];
  fprintf(stderr, "p=%d C=%d start_cost=%lld final_cost=%lld iters=%lld secs=%.1f s=%d\n", p, C, start_cost, cost, it, now() - t0, s);
  printf("%lld %lld %.2f %d\n", cost, it, now() - t0, s);
  { FILE *g = fopen(argv[6], "w"); int v[3];
    for(int i = 0; i < N; i++) if(inS[i]){ coords(i, v); fprintf(g, "%d %d %d\n", v[0], v[1], v[2]); } fclose(g); }
  return cost == 0 ? 0 : 3;
}
