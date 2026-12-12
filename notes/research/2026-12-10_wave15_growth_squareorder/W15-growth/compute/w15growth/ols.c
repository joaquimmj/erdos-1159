// Orbit-level weighted local search for [1,C]-blocking sets.
// input file: nP nL ; then nP orbit sizes ; then for each line orbit: wL k  (o c)*k
// usage: ./ols file C seconds seed [seedfile_of_orbit_ids]
// prints SOLVED + orbit ids line "SOL o1 o2 ..." on success.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static unsigned long long rs=88172645463325252ULL;
static inline unsigned long long rnd64(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static inline double urand(void){ return (rnd64()>>11)*(1.0/9007199254740992.0); }
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+1e-9*t.tv_nsec; }
int nP,nL,C; int *osz; int *lo,*lv,*lc; int *po,*pv,*pc; long *wl; int *ld; int *in; long *w;
static inline int pen(int c){ return c<1?1:(c>C?c-C:0); }
static inline long delta(int j){ long s=0; int sg=in[j]?-1:1;
  for(int k=po[j];k<po[j+1];k++){ int L=pv[k]; int c=ld[L]; s+= w[L]*(pen(c+sg*pc[k])-pen(c)); } return s; }
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); C=atoi(argv[2]); double T=atof(argv[3]); rs^=atoll(argv[4])*2654435761ULL+12345;
  if(fscanf(f,"%d %d",&nP,&nL)!=2) return 2;
  osz=malloc(sizeof(int)*nP); for(int i=0;i<nP;i++) fscanf(f,"%d",&osz[i]);
  wl=malloc(sizeof(long)*nL); lo=malloc(sizeof(int)*(nL+1));
  int cap=1<<20; lv=malloc(sizeof(int)*cap); lc=malloc(sizeof(int)*cap); int m=0;
  int *deg=calloc(nP,sizeof(int));
  for(int L=0;L<nL;L++){ int k; fscanf(f,"%ld %d",&wl[L],&k); lo[L]=m; for(int t=0;t<k;t++){ if(m>=cap){cap*=2; lv=realloc(lv,sizeof(int)*cap); lc=realloc(lc,sizeof(int)*cap);} fscanf(f,"%d %d",&lv[m],&lc[m]); deg[lv[m]]++; m++; } }
  lo[nL]=m; fclose(f);
  po=malloc(sizeof(int)*(nP+1)); po[0]=0; for(int i=0;i<nP;i++) po[i+1]=po[i]+deg[i];
  pv=malloc(sizeof(int)*m); pc=malloc(sizeof(int)*m); int *fill=calloc(nP,sizeof(int));
  for(int L=0;L<nL;L++) for(int k=lo[L];k<lo[L+1];k++){ int j=lv[k]; pv[po[j]+fill[j]]=L; pc[po[j]+fill[j]]=lc[k]; fill[j]++; }
  ld=calloc(nL,sizeof(int)); in=calloc(nP,sizeof(int)); w=malloc(sizeof(long)*nL);
  for(int L=0;L<nL;L++) w[L]=1; // uniform start (line orbit weight could be wl)
  // forbid orbits with a count > C on some line
  char *bad=calloc(nP,1); for(int k=0;k<m;k++) if(lc[k]>C) bad[lv[k]]=1;
  if(argc>5){ FILE*g=fopen(argv[5],"r"); int o; while(fscanf(g,"%d",&o)==1) if(o>=0&&o<nP&&!bad[o]) in[o]=1; fclose(g); }
  else { double dens=0.5*(C+1)/ ( (double)0 + 1.0); // choose by expected load
    // estimate line length: sum of counts in first line
    int len=0; for(int k=lo[0];k<lo[1];k++) len+=lc[k]; dens=0.5*(C+1)/len;
    for(int j=0;j<nP;j++) if(!bad[j] && urand()<dens) in[j]=1; }
  for(int L=0;L<nL;L++){ int s=0; for(int k=lo[L];k<lo[L+1];k++) if(in[lv[k]]) s+=lc[k]; ld[L]=s; }
  long viol=0; int nviol=0; for(int L=0;L<nL;L++){ viol+=pen(ld[L]); if(pen(ld[L])) nviol++; }
  int *vl=malloc(sizeof(int)*nL), *vpos=malloc(sizeof(int)*nL); int nv=0;
  for(int L=0;L<nL;L++){ vpos[L]=-1; if(pen(ld[L])){ vpos[L]=nv; vl[nv++]=L; } }
  long *tabu=calloc(nP,sizeof(long)); int *cand=malloc(sizeof(int)*nP);
  long best=viol; double t0=now(); long it=0; long lastimp=0;
  int tt = 3 + nP/200;
  while(nv>0){
    if((it&1023)==0 && now()-t0>T) break;
    it++;
    int L=vl[rnd64()%nv];
    long bd=1L<<60; int nb=0;
    for(int k=lo[L];k<lo[L+1];k++){ int j=lv[k]; if(bad[j]) continue;
      if(ld[L]<1 && in[j]) continue; if(ld[L]>C && !in[j]) continue;
      if(tabu[j]>it) continue; long dd=delta(j); if(dd<bd){bd=dd;nb=0;} if(dd==bd) cand[nb++]=j; }
    if(nb==0) continue;
    if(bd>=0){ w[L]+=1; if(urand()<0.5) continue; }
    int j=cand[rnd64()%nb]; int sg=in[j]?-1:1; in[j]^=1;
    for(int k=po[j];k<po[j+1];k++){ int M=pv[k]; int c=ld[M]; int c2=c+sg*pc[k]; viol+=pen(c2)-pen(c); ld[M]=c2;
      if(pen(c2)&&vpos[M]<0){ vpos[M]=nv; vl[nv++]=M; }
      else if(!pen(c2)&&vpos[M]>=0){ int q=vpos[M]; int last=vl[--nv]; vl[q]=last; vpos[last]=q; vpos[M]=-1; } }
    tabu[j]=it+tt+(rnd64()%3);
    if(viol<best){best=viol; lastimp=it;}
    if(it-lastimp>2000000){ // mild weight smoothing
      for(int M=0;M<nL;M++) if(w[M]>1) w[M]=1+(w[M]-1)/2; lastimp=it; }
  }
  long sz=0; for(int j=0;j<nP;j++) if(in[j]) sz+=osz[j];
  // recheck
  long v2=0; for(int L2=0;L2<nL;L2++){ int s=0; for(int k=lo[L2];k<lo[L2+1];k++) if(in[lv[k]]) s+=lc[k]; v2+=pen(s); }
  printf("RES C=%d solved=%d best=%ld final=%ld size=%ld time=%.1f it=%ld\n",C,v2==0,best,v2,sz,now()-t0,it);
  if(v2==0){ printf("SOL"); for(int j=0;j<nP;j++) if(in[j]) printf(" %d",j); printf("\n"); }
  return v2==0?0:1;
}
