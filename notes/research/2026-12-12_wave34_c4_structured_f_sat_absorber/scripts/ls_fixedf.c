// Local search for the hybrid two-graph shape (fixed f, free g with one point per column, free I on l_inf),
// and for the unrestricted shape (no fixed points, no column constraint) as a baseline.
// Instance file (written by mkinst.py):  N nL C\n  then nL lines "k i1 ... ik"\n  then N ints fixed[0/1]\n
//   then N ints col[] (column index of an affine free point, -1 = no column constraint).
// usage: ./ls_fixedf inst.txt seconds seed  -> prints "SOLVED t=.. flips=.." or "BEST cost=.."; on success writes
//   the set to stdout as "S: i1 i2 ..."
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define MAXN 2400
#define MAXK 64
int N, nL, C;
int ln[MAXN][MAXK], lk[MAXN];
int thr[MAXN][MAXK], tk[MAXN];
int fixedp[MAXN], col[MAXN], inS[MAXN], cnt[MAXN], colpt[MAXN], tabu[MAXN];
int viol[MAXN], vpos[MAXN], nv = 0;
static unsigned long long rs;
static inline unsigned rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)(rs >> 11); }
static inline int pen(int c) { return c < 1 ? 1 - c : (c > C ? c - C : 0); }
void setv(int l) {
  int bad = pen(cnt[l]) > 0;
  if (bad && vpos[l] < 0) { vpos[l] = nv; viol[nv++] = l; }
  if (!bad && vpos[l] >= 0) { int k = vpos[l]; viol[k] = viol[--nv]; vpos[viol[k]] = k; vpos[l] = -1; }
}
void flip(int P, int on) {
  inS[P] = on;
  for (int j = 0; j < tk[P]; j++) { int l = thr[P][j]; cnt[l] += on ? 1 : -1; setv(l); }
  if (col[P] >= 0) colpt[col[P]] = on ? P : -1;
}
int dadd(int P) { int d = 0; for (int j = 0; j < tk[P]; j++) { int c = cnt[thr[P][j]]; d += pen(c + 1) - pen(c); } return d; }
int drem_(int P) { int d = 0; for (int j = 0; j < tk[P]; j++) { int c = cnt[thr[P][j]]; d += pen(c - 1) - pen(c); } return d; }
int shared(int P, int R) {
  for (int a = 0; a < tk[P]; a++) for (int b = 0; b < tk[R]; b++) if (thr[P][a] == thr[R][b]) return thr[P][a];
  return -1;
}
// delta of "add P" (with the column partner removed if any)
int dmove_add(int P) {
  int d = dadd(P);
  if (col[P] >= 0 && colpt[col[P]] >= 0) {
    int R = colpt[col[P]];
    d += drem_(R);
    int l = shared(P, R), c = cnt[l];
    d -= (pen(c + 1) - pen(c)) + (pen(c - 1) - pen(c));  // on the shared line the net change is 0
  }
  return d;
}
void do_add(int P) {
  if (col[P] >= 0 && colpt[col[P]] >= 0) flip(colpt[col[P]], 0);
  flip(P, 1);
}
int main(int argc, char **argv) {
  FILE *fp = fopen(argv[1], "r");
  double secs = atof(argv[2]);
  rs = atoll(argv[3]) * 2654435761ULL + 12345;
  if (fscanf(fp, "%d %d %d", &N, &nL, &C) != 3) return 1;
  for (int l = 0; l < nL; l++) {
    if (fscanf(fp, "%d", &lk[l]) != 1) return 1;
    for (int j = 0; j < lk[l]; j++) { int i; if (fscanf(fp, "%d", &i) != 1) return 1; ln[l][j] = i; thr[i][tk[i]++] = l; }
  }
  for (int i = 0; i < N; i++) if (fscanf(fp, "%d", &fixedp[i]) != 1) return 1;
  for (int i = 0; i < N; i++) if (fscanf(fp, "%d", &col[i]) != 1) return 1;
  fclose(fp);
  for (int i = 0; i < N; i++) colpt[i] = -1;
  for (int l = 0; l < nL; l++) vpos[l] = -1;
  for (int i = 0; i < N; i++) if (fixedp[i]) { inS[i] = 1; for (int j = 0; j < tk[i]; j++) cnt[thr[i][j]]++; }
  for (int l = 0; l < nL; l++) setv(l);
  // greedy-ish random start: cover uncovered lines
  clock_t t0 = clock();
  long flips = 0, it = 0;
  int best = 1 << 30;
  while (1) {
    if (nv == 0) break;
    if ((it & 1023) == 0 && (double)(clock() - t0) / CLOCKS_PER_SEC > secs) break;
    it++;
    int l = viol[rnd() % nv];
    int cand[MAXK], nc = 0, bd = 1 << 30, under = cnt[l] < 1;
    int dl[MAXK];
    for (int j = 0; j < lk[l]; j++) {
      int P = ln[l][j];
      if (fixedp[P]) continue;
      if (under && inS[P]) continue;
      if (!under && !inS[P]) continue;
      int d = under ? dmove_add(P) : drem_(P);
      int tb = tabu[P] > flips;
      if (tb && d >= 0) continue;  // aspiration only for improving moves
      dl[nc] = d; cand[nc++] = P;
      if (d < bd) bd = d;
    }
    if (nc == 0) continue;
    int P;
    if (rnd() % 100 < 10) P = cand[rnd() % nc];
    else { int k = 0, pick[MAXK]; for (int j = 0; j < nc; j++) if (dl[j] == bd) pick[k++] = cand[j]; P = pick[rnd() % k]; }
    if (under) do_add(P); else flip(P, 0);
    tabu[P] = flips + 3 + rnd() % 8;
    flips++;
    int cost = 0;
    if (nv < best) { for (int k = 0; k < nv; k++) cost += pen(cnt[viol[k]]); if (cost < best) best = cost; }
  }
  double t = (double)(clock() - t0) / CLOCKS_PER_SEC;
  if (nv == 0) {
    printf("SOLVED t=%.2f flips=%ld\nS:", t, flips);
    for (int i = 0; i < N; i++) if (inS[i]) printf(" %d", i);
    printf("\n");
  } else printf("BEST viol_lines_min=%d t=%.2f flips=%ld\n", best, t, flips);
  return 0;
}
