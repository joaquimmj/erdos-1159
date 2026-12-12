// Random-placement unions of pieces in PG(2,p). Usage: ru p piece nmax trials mode seed
// piece: 0 conic, 1 elliptic cubic, 2 random point (single), 3 random half-line subset (p/2 pts on a line)
// mode 0: independent uniform PGL placements; mode 1: greedy best-of-T (T=32) maximizing newly hit empty lines, tie->min max load
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int p,N; static int *ptx; // point coords
static int *lp; // lines: N*(p+1) points
static uint64_t rs;
static uint64_t rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs;}
static int md(long a){a%=p; if(a<0)a+=p; return (int)a;}
static int inv(int a){int r=1,e=p-2;long b=a;while(e){if(e&1)r=(int)((long)r*b%p);b=b*b%p;e>>=1;}return r;}
static int pidx(int x,int y,int z){ // normalized index
  x=md(x);y=md(y);z=md(z);
  if(z){int i=inv(z);x=(int)((long)x*i%p);y=(int)((long)y*i%p);return x*p+y;}
  if(y){int i=inv(y);x=(int)((long)x*i%p);return p*p+x;}
  return p*p+p;}
static void coords(int i,int*v){ if(i<p*p){v[0]=i/p;v[1]=i%p;v[2]=1;} else if(i<p*p+p){v[0]=i-p*p;v[1]=1;v[2]=0;} else {v[0]=1;v[1]=0;v[2]=0;}}
static int base[4096][3]; static int nb;
static void make_base(int piece){
  nb=0;
  if(piece==0){ for(int t=0;t<p;t++){base[nb][0]=t*t%p;base[nb][1]=t;base[nb][2]=1;nb++;} base[nb][0]=1;base[nb][1]=0;base[nb][2]=0;nb++; }
  else if(piece==1){ int a,b; do{a=rnd()%p;b=rnd()%p;}while(md(4L*a*a%p*a+27L*b*b)==0);
    for(int x=0;x<p;x++)for(int y=0;y<p;y++) if(md((long)y*y-((long)x*x%p*x+(long)a*x+b))==0){base[nb][0]=x;base[nb][1]=y;base[nb][2]=1;nb++;}
    base[nb][0]=0;base[nb][1]=1;base[nb][2]=0;nb++; }
  else if(piece==2){ base[0][0]=0;base[0][1]=0;base[0][2]=1;nb=1;}
  else if(piece==3){ int k=0; for(int t=0;t<p && k<p/2;t++){ if(rnd()%2){base[nb][0]=t;base[nb][1]=0;base[nb][2]=1;nb++;k++;}} }
}
static void randmat(int A[3][3]){ for(;;){ for(int i=0;i<3;i++)for(int j=0;j<3;j++)A[i][j]=rnd()%p;
  long d=(long)A[0][0]*((long)A[1][1]*A[2][2]-(long)A[1][2]*A[2][1])-(long)A[0][1]*((long)A[1][0]*A[2][2]-(long)A[1][2]*A[2][0])+(long)A[0][2]*((long)A[1][0]*A[2][1]-(long)A[1][1]*A[2][0]);
  if(md(d)) return; } }
static int piecepts[4096]; static int np_;
static void place(int A[3][3]){ np_=0; for(int k=0;k<nb;k++){ long v[3]; for(int i=0;i<3;i++){v[i]=0;for(int j=0;j<3;j++)v[i]+=(long)A[i][j]*base[k][j];} piecepts[np_++]=pidx((int)(v[0]%p),(int)(v[1]%p),(int)(v[2]%p)); } }
int main(int argc,char**argv){
  p=atoi(argv[1]); int piece=atoi(argv[2]); int nmax=atoi(argv[3]); int trials=atoi(argv[4]); int mode=atoi(argv[5]); rs=strtoull(argv[6],0,10)*2654435761ULL+12345;
  N=p*p+p+1;
  // lines through point: build via point coords and line coords dot
  int *ptl=malloc(sizeof(int)*N*(p+1)); int *cnt=calloc(N,sizeof(int));
  for(int l=0;l<N;l++){int a[3];coords(l,a); for(int P=0;P<N;P++){int v[3];coords(P,v); if(md((long)a[0]*v[0]+(long)a[1]*v[1]+(long)a[2]*v[2])==0){ptl[P*(p+1)+cnt[P]++]=l;}}}
  char *inS=malloc(N); int *load=malloc(sizeof(int)*N);
  for(int tr=0;tr<trials;tr++){
    memset(inS,0,N); memset(load,0,sizeof(int)*N); int empty=N, mx=0;
    for(int n=1;n<=nmax;n++){
      if(piece==1||piece==3) make_base(piece); else if(n==1&&tr==0) make_base(piece);
      int A[3][3]; int best[4096],nbest=0; 
      int T = mode? 32:1; long bestsc=-(1L<<62);
      for(int t=0;t<T;t++){ randmat(A); place(A);
        long sc=0; int newmx=mx;
        if(mode){ // count new hit empty lines and resulting max load
          static int tmp[1]; (void)tmp;
          // mark
          for(int k=0;k<np_;k++){int P=piecepts[k]; if(inS[P]) continue; inS[P]=2; }
          for(int k=0;k<np_;k++){int P=piecepts[k]; if(inS[P]!=2) continue; for(int j=0;j<=p;j++){int l=ptl[P*(p+1)+j]; if(load[l]==0) {load[l]=-1; sc++;} } }
          // undo marks and temporary -1
          for(int k=0;k<np_;k++){int P=piecepts[k]; if(inS[P]==2){ for(int j=0;j<=p;j++){int l=ptl[P*(p+1)+j]; if(load[l]==-1) load[l]=0;} } }
          // compute new max load
          for(int k=0;k<np_;k++){int P=piecepts[k]; if(inS[P]==2){ for(int j=0;j<=p;j++){int l=ptl[P*(p+1)+j]; load[l]++; if(load[l]>newmx)newmx=load[l];}}}
          for(int k=0;k<np_;k++){int P=piecepts[k]; if(inS[P]==2){ for(int j=0;j<=p;j++){int l=ptl[P*(p+1)+j]; load[l]--;} inS[P]=0;}}
          sc = sc*1000 - (long)newmx*100000; 
        }
        if(sc>bestsc){bestsc=sc; nbest=np_; memcpy(best,piecepts,sizeof(int)*np_);}
      }
      for(int k=0;k<nbest;k++){int P=best[k]; if(inS[P])continue; inS[P]=1; for(int j=0;j<=p;j++){int l=ptl[P*(p+1)+j]; if(load[l]==0)empty--; load[l]++; if(load[l]>mx)mx=load[l];}}
      printf("%d %d %d %d %d\n",tr,n,empty,mx,0);
    }
  }
  return 0;}
