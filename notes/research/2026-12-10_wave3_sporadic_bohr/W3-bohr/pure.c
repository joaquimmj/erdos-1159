// pure Bohr + forced points at infinity: exact optimal cap over T for given Gamma
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static unsigned long long s_=88172645463325252ULL;
static unsigned long long rnd(){s_^=s_<<13;s_^=s_>>7;s_^=s_<<17;return s_;}
int p,H; int *rho; int *Mx; int *Hd; int *cum;
// returns best cap, sets bestT
int evalG(int r,int (*G)[2],int *bestT,int *bestI,long *bestsz){
  for(int x=0;x<p;x++)for(int y=0;y<p;y++){int m=0;for(int i=0;i<r;i++){int v=(G[i][0]*x+G[i][1]*y)%p;if(p-v<v)v=p-v;if(v>m)m=v;}rho[x*p+y]=m;}
  // per direction d: Mx[d*H+T]=max load at threshold T, Hd[d]=max over lines of min rho
  for(int d=0;d<=p;d++){
    for(int T=0;T<H;T++)Mx[d*H+T]=0;
    Hd[d]=0;
    for(int c=0;c<p;c++){
      memset(cum,0,sizeof(int)*H);
      for(int x=0;x<p;x++){int id = d<p ? x*p+((d*x+c)%p) : c*p+x; cum[rho[id]]++;}
      int mn=-1;for(int T=0;T<H;T++){if(mn<0&&cum[T])mn=T; if(T)cum[T]+=cum[T-1]; if(cum[T]>Mx[d*H+T])Mx[d*H+T]=cum[T];}
      if(mn>Hd[d])Hd[d]=mn;
    }
  }
  int best=1<<30;
  for(int T=0;T<H;T++){
    int I=0,ml=0;
    for(int d=0;d<=p;d++){int l=Mx[d*H+T]; if(Hd[d]>T){I++;l++;} if(l>ml)ml=l;}
    int cap= I>ml?I:ml;
    if(cap<best){best=cap;*bestT=T;*bestI=I;long sz=0;for(int i=0;i<p*p;i++)if(rho[i]<=T)sz++;*bestsz=sz;}
  }
  return best;
}
int main(int argc,char**argv){
  p=atoi(argv[1]);int r=atoi(argv[2]);int trials=atoi(argv[3]);s_+=atoi(argv[4])*7919ULL;
  H=p/2+1; rho=malloc(sizeof(int)*p*p);Mx=malloc(sizeof(int)*(p+1)*H);Hd=malloc(sizeof(int)*(p+1));cum=malloc(sizeof(int)*H);
  int G[64][2],BG[64][2];int best=1<<30,bT=0,bI=0;long bs=0;
  for(int t=0;t<trials;t++){
    for(int i=0;i<r;i++){G[i][0]=rnd()%p;G[i][1]=rnd()%p;if(!G[i][0]&&!G[i][1])G[i][1]=1;}
    int T,I;long sz;int c=evalG(r,G,&T,&I,&sz);
    if(c<best){best=c;bT=T;bI=I;bs=sz;memcpy(BG,G,sizeof(G));}
  }
  printf("p=%d r=%d best=%d T=%d delta=%.3f I=%d size=%ld G=",p,r,best,bT,(double)bT/p,bI,bs);
  for(int i=0;i<r;i++)printf("(%d,%d)",BG[i][0],BG[i][1]);printf("\n");
}
