/* Independent re-check: quartics f = h + z*g in normal form over F_q (q prime).
   f(x,y,1) = h(x,y) + u x^2y + v xy^2 + c1 x^2 + c2 xy + c3 y^2 + c4 x + c5 y + c6,
   h = xy(x-y)(x-lam y).  On z=0 f = h: zeros exactly (0:1:0),(1:0:0),(1:1:0),(lam:1:0).
   usage: qv search q [lam_list_csv|all] [uv_lo uv_hi]   (uv index: 0=(0,0),1=(0,1),2+t=(1,t))
          qv eval q lam u v c1 c2 c3 c4 c5 c6               */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#define MAXW 6
static int q, W, NL;               /* NL = affine-visible lines (all but z=0) */
static uint64_t LM[400][MAXW];     /* affine point mask per line */
static int INF[400];               /* 1 if point at infinity of line is a zero of h */
static int la[400], lb[400], lc[400];
static int md(long a){ a%=q; return a<0?a+q:a; }
static int hval(int lam,int x,int y){ return md((long)x*y%q*md(x-y)%q*md(x-(long)lam*y)); }
static void setup_lines(int lam){
  NL=0;
  for(int a=0;a<=1;a++) for(int b=0;b<q;b++) for(int c=0;c<q;c++){
    if(a==0 && b!=1) continue;     /* lines a x + b y + c z = 0, (a,b) normalised: (1,b) or (0,1) */
    memset(LM[NL],0,sizeof LM[NL]);
    for(int x=0;x<q;x++) for(int y=0;y<q;y++) if(md((long)a*x+(long)b*y+c)==0){int i=x*q+y; LM[NL][i>>6]|=1ULL<<(i&63);}
    INF[NL] = hval(lam, b, md(-a))==0;   /* infinity point (b:-a:0) */
    la[NL]=a; lb[NL]=b; lc[NL]=c; NL++;
  }
}
static int lamrep(int lam){ /* is lam the minimal element of its S3 orbit? */
  int inv[64]; for(int i=1;i<q;i++) for(int j=1;j<q;j++) if(i*j%q==1) inv[i]=j;
  int o[6]={lam, inv[lam], md(1-lam), inv[md(1-lam)], md((long)lam*inv[md(lam-1)]), md((long)(lam-1)*inv[lam])};
  for(int i=0;i<6;i++) if(o[i]<lam) return 0;
  return 1;
}
int main(int argc,char**argv){
  if(argc<3){fprintf(stderr,"usage\n");return 1;}
  q=atoi(argv[2]); W=(q*q+63)/64;
  if(!strcmp(argv[1],"eval")){
    int lam=atoi(argv[3]),u=atoi(argv[4]),v=atoi(argv[5]),c[6]; for(int i=0;i<6;i++)c[i]=atoi(argv[6+i]);
    setup_lines(lam);
    int hist[64]={0}; hist[4]++; /* line z=0 */
    uint64_t Z[MAXW]={0};
    for(int x=0;x<q;x++)for(int y=0;y<q;y++){
      long f=hval(lam,x,y)+(long)u*x*x*y+(long)v*x*y*y+(long)c[0]*x*x+(long)c[1]*x*y+(long)c[2]*y*y+(long)c[3]*x+(long)c[4]*y+c[5];
      if(md(f)==0){int i=x*q+y; Z[i>>6]|=1ULL<<(i&63); printf("P %d %d 1\n",x,y);}
    }
    printf("P 0 1 0\nP 1 0 0\nP 1 1 0\nP %d 1 0\n",lam);
    for(int l=0;l<NL;l++){int n=INF[l]; for(int w=0;w<W;w++) n+=__builtin_popcountll(Z[w]&LM[l][w]); hist[n]++;}
    printf("H"); for(int k=0;k<=q+1;k++) printf(" %d",hist[k]); printf("\n");
    return 0;
  }
  /* search */
  int lams[64],nlam=0;
  if(argc>3 && strcmp(argv[3],"all")){ char*s=strdup(argv[3]); for(char*t=strtok(s,",");t;t=strtok(0,",")) lams[nlam++]=atoi(t); }
  else for(int l=2;l<q;l++) if(lamrep(l)) lams[nlam++]=l;
  int uvlo=0, uvhi=q+2; if(argc>5){uvlo=atoi(argv[4]); uvhi=atoi(argv[5]);}
  printf("q=%d lam reps:",q); for(int i=0;i<nlam;i++) printf(" %d",lams[i]); printf("  uv %d..%d\n",uvlo,uvhi-1); fflush(stdout);
  long long tested=0, hits=0; int best=1<<30; long long nbest=0; char bestdesc[256]="";
  clock_t t0=clock();
  static uint64_t VM[64][MAXW]; static int A[400], F0[400];
  for(int li=0;li<nlam;li++){ int lam=lams[li]; setup_lines(lam);
   for(int uv=uvlo;uv<uvhi;uv++){ int u= uv<2?0:1, v= uv==0?0: uv==1?1: uv-2;
    for(int x=0;x<q;x++)for(int y=0;y<q;y++) F0[x*q+y]=md(hval(lam,x,y)+(long)u*x*x*y+(long)v*x*y*y);
    int c[6];
    for(c[0]=0;c[0]<q;c[0]++)for(c[1]=0;c[1]<q;c[1]++)for(c[2]=0;c[2]<q;c[2]++)for(c[3]=0;c[3]<q;c[3]++)for(c[4]=0;c[4]<q;c[4]++){
      memset(VM,0,sizeof(uint64_t)*MAXW*q);
      for(int x=0;x<q;x++)for(int y=0;y<q;y++){int i=x*q+y;
        int a=md(F0[i]+(long)c[0]*x*x+(long)c[1]*x*y+(long)c[2]*y*y+(long)c[3]*x+(long)c[4]*y);
        VM[a][i>>6]|=1ULL<<(i&63);}
      for(c[5]=0;c[5]<q;c[5]++){
        uint64_t*Z=VM[md(-c[5])]; tested++;
        int miss=0, bad=0;
        for(int l=0;l<NL;l++){int n=INF[l]; for(int w=0;w<W;w++) n+=__builtin_popcountll(Z[w]&LM[l][w]);
          if(n>4){bad=1;break;} if(n==0 && ++miss>best){bad=1;break;}}
        if(bad) continue;
        if(miss==0){hits++; printf("HIT lam=%d u=%d v=%d c=%d %d %d %d %d %d\n",lam,u,v,c[0],c[1],c[2],c[3],c[4],c[5]); fflush(stdout);}
        if(miss<best){best=miss;nbest=0; sprintf(bestdesc,"lam=%d u=%d v=%d c=%d %d %d %d %d %d",lam,u,v,c[0],c[1],c[2],c[3],c[4],c[5]);}
        nbest++;
      }
    }
   }
  }
  printf("DONE q=%d tested=%lld hits=%lld best_missed_lines=%d (forms attaining: %lld, e.g. %s) cpu=%.1fs\n",
    q,tested,hits,best,nbest,bestdesc,(double)(clock()-t0)/CLOCKS_PER_SEC);
  return 0;
}
