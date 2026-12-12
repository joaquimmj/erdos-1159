/* vt.c: tabu search for the cap-4 violation cost sum_L g(|S cap L|) (independent of vc.c).
   Maintains the exact flip gain of every point; each step flips the best non-tabu point
   (aspiration if it beats the best), random tie-break; tabu tenure tt + rand(tr);
   restarts from perturbations of the best set (kick of k random flips) or fresh random sets.
   Usage: ./vt plane.txt seconds seed outprefix [maxnoimp kick] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static int q,N,K1,*lp,*pl,*x,*y,*bestx,*tabu; static long long G[1024],*dl;
static unsigned long long rs; static inline unsigned long long rng(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+1e-9*t.tv_nsec; }
static long long gfun(int v){ return ((v%3)!=1) + (long long)(v-1)*(v-4)/2; }
static long long init(void){ long long c=0; for(int L=0;L<N;L++){int s=0; for(int j=0;j<K1;j++) s+=x[lp[L*K1+j]]; y[L]=s; c+=G[s];}
  for(int P=0;P<N;P++){ int d=x[P]?-1:1; long long a=0; for(int j=0;j<K1;j++){int v=y[pl[P*K1+j]]; a+=G[v+d]-G[v];} dl[P]=a; } return c; }
static void flip(int P){ int d=x[P]?-1:1; x[P]^=1;
  for(int j=0;j<K1;j++){ int L=pl[P*K1+j]; int v=y[L], w=v+d; y[L]=w;
    for(int k=0;k<K1;k++){ int Q=lp[L*K1+k]; if(Q==P) continue; int e=x[Q]?-1:1; dl[Q]+= (G[w+e]-G[w])-(G[v+e]-G[v]); } }
  dl[P]=-dl[P]; }
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); double secs=atof(argv[2]); rs=0xD1B54A32D192ED03ULL^((unsigned long long)atoll(argv[3])*0x9E3779B97F4A7C15ULL); if(!rs)rs=1; const char*out=argv[4];
  long long maxnoimp = argc>5? atoll(argv[5]) : 20000; int kick = argc>6? atoi(argv[6]) : 0;
  if(fscanf(f,"%d %d",&q,&N)!=2) return 1; K1=q+1; lp=malloc(sizeof(int)*N*K1); pl=malloc(sizeof(int)*N*K1); int*deg=calloc(N,sizeof(int));
  for(int L=0;L<N;L++) for(int j=0;j<K1;j++){int P; if(fscanf(f,"%d",&P)!=1) return 1; lp[L*K1+j]=P; pl[P*K1+deg[P]++]=L;} fclose(f);
  for(int v=0;v<1024;v++) G[v]=gfun(v);
  x=calloc(N,sizeof(int)); y=calloc(N,sizeof(int)); bestx=calloc(N,sizeof(int)); tabu=calloc(N,sizeof(int)); dl=calloc(N,sizeof(long long));
  if(!kick) kick = q/2+2;
  char ln[512]; snprintf(ln,sizeof ln,"%s.log",out); FILE*lg=fopen(ln,"w"); fprintf(lg,"# tabu q=%d N=%d maxnoimp=%lld kick=%d seed=%s\n",q,N,maxnoimp,kick,argv[3]);
  long long best=-1; double t0=now(); int round=0; long long it=0;
  while(now()-t0<secs){
    if(best<0 || round%5==0){ for(int P=0;P<N;P++) x[P]= (rng()%1000) < (unsigned)(2200/q); }
    else { memcpy(x,bestx,sizeof(int)*N); for(int k=0;k<kick;k++) x[rng()%N]^=1; }
    long long c=init(), rb=c, noimp=0; memset(tabu,0,sizeof(int)*N);
    while(noimp<maxnoimp){
      it++; long long bd=1LL<<60; int bp=-1, nb=0;
      for(int P=0;P<N;P++){ long long d=dl[P]; if(tabu[P]>it && !(c+d<best)) continue;
        if(d<bd){bd=d;bp=P;nb=1;} else if(d==bd){ nb++; if(rng()%nb==0) bp=P; } }
      if(bp<0) break;
      flip(bp); c+=bd; tabu[bp]=it+ 7 + q/2 + rng()%(q+1);
      if(c<rb){rb=c;noimp=0;} else noimp++;
      if(best<0||c<best){best=c; memcpy(bestx,x,sizeof(int)*N); if(best==0) break;}
      if((it&0x3FFF)==0 && now()-t0>secs) break;
    }
    fprintf(lg,"round %d round_best %lld global_best %lld it %lld t %.1f\n",round,rb,best,it,now()-t0); fflush(lg);
    round++; if(best==0) break;
  }
  memcpy(x,bestx,sizeof(int)*N); long long chk=init(); int s=0; for(int P=0;P<N;P++) s+=x[P];
  int h[64]={0}; for(int L=0;L<N;L++){int v=y[L]; if(v>63)v=63; h[v]++;}
  fprintf(lg,"BEST cost %lld recheck %lld size %d rounds %d\nloads:",best,chk,s,round); for(int v=0;v<64;v++) if(h[v]) fprintf(lg," t%d=%d",v,h[v]); fprintf(lg,"\n"); fclose(lg);
  snprintf(ln,sizeof ln,"%s.set",out); FILE*so=fopen(ln,"w"); fprintf(so,"# q=%d cost=%lld size=%d\n",q,chk,s); for(int P=0;P<N;P++) if(x[P]) fprintf(so,"%d\n",P); fclose(so);
  printf("q=%d best=%lld size=%d rounds=%d\n",q,chk,s,round); return 0; }
