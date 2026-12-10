// Simulated annealing for approximate collinear Steiner triple systems in PG(2,p).
// Minimise D = sum over lines of f(load), f = {0,0,1,0,W4,BIG...}: D counts pairs of R
// not on a 3-rich line (2-lines count 1, 4-lines count 6*W4/6) ; loads >= 5 forbidden (BIG).
// usage: sts_anneal p m iters seed T0 T1 w4 [maxload]
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int p,N;
static int *ptc; // point coords 3*N
static int *lp;  // line points N*(p+1)
static int *pl;  // point lines N*(p+1)
static int idx(int a,int b,int c){ // normalized index
  a%=p;b%=p;c%=p; if(a<0)a+=p; if(b<0)b+=p; if(c<0)c+=p;
  int inv[1]; (void)inv;
  if(c){ // scale c->1
    long ic=1; for(int e=p-2,bb=c;e;e>>=1,bb=(long)bb*bb%p) if(e&1) ic=ic*bb%p;
    return (int)((a*ic%p)*p + b*ic%p);
  } else if(b){ long ib=1; for(int e=p-2,bb=b;e;e>>=1,bb=(long)bb*bb%p) if(e&1) ib=ib*bb%p;
    return p*p + (int)(a*ib%p);
  } else return p*p+p;
}
static unsigned long long rs;
static inline unsigned long long rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static inline double urand(){ return (rnd()>>11)*(1.0/9007199254740992.0);}
int main(int argc,char**argv){
  p=atoi(argv[1]); int m=atoi(argv[2]); long iters=atol(argv[3]); rs=atoll(argv[4])*2654435761ULL+12345;
  double T0=atof(argv[5]),T1=atof(argv[6]); double w4=atof(argv[7]); int maxload = argc>8?atoi(argv[8]):4;
  N=p*p+p+1; int K=p+1;
  ptc=malloc(sizeof(int)*3*N);
  for(int a=0;a<p;a++)for(int b=0;b<p;b++){int i=a*p+b;ptc[3*i]=a;ptc[3*i+1]=b;ptc[3*i+2]=1;}
  for(int a=0;a<p;a++){int i=p*p+a;ptc[3*i]=a;ptc[3*i+1]=1;ptc[3*i+2]=0;}
  {int i=p*p+p;ptc[3*i]=1;ptc[3*i+1]=0;ptc[3*i+2]=0;}
  lp=malloc(sizeof(int)*N*K); pl=malloc(sizeof(int)*N*K); int *cl=calloc(N,sizeof(int)),*cp=calloc(N,sizeof(int));
  for(int l=0;l<N;l++) for(int x=0;x<N;x++){
    long s=(long)ptc[3*l]*ptc[3*x]+(long)ptc[3*l+1]*ptc[3*x+1]+(long)ptc[3*l+2]*ptc[3*x+2];
    if(s%p==0){ lp[l*K+cl[l]++]=x; pl[x*K+cp[x]++]=l; }
  }
  double f[64]; for(int r=0;r<64;r++) f[r]= (r<=maxload)? 0:1e6*(r-maxload);
  f[2]=1; f[3]=0; if(maxload>=4) f[4]=6*w4; for(int r=5;r<=maxload;r++) f[r]=r*(r-1)/2.0;
  char *in=calloc(N,1); int *load=calloc(N,sizeof(int)); int *R=malloc(sizeof(int)*N); int *pos=malloc(sizeof(int)*N);
  int *out=malloc(sizeof(int)*N);
  // random start
  for(int i=0;i<N;i++) out[i]=i;
  for(int i=0;i<m;i++){ int j=i+rnd()%(N-i); int t=out[i];out[i]=out[j];out[j]=t; }
  int nout=0;
  if(argc>9){ FILE*fi=fopen(argv[9],"r"); int a,b,c,k=0; while(fscanf(fi,"%d %d %d",&a,&b,&c)==3){ int x=idx(a,b,c); for(int t=0;t<N;t++) if(out[t]==x){ int u=out[k];out[k]=x;out[t]=u; break;} k++; } fclose(fi); if(k!=m){fprintf(stderr,"seed size %d != m\n",k);} }
  for(int i=0;i<m;i++){ R[i]=out[i]; in[R[i]]=1; }
  for(int i=0;i<N;i++) if(!in[i]) out[nout++]=i;
  for(int i=0;i<nout;i++) pos[out[i]]=i;
  for(int i=0;i<m;i++) pos[R[i]]=i;
  double cost=0; for(int i=0;i<m;i++) for(int k=0;k<K;k++) load[pl[R[i]*K+k]]++;
  for(int l=0;l<N;l++) cost+=f[load[l]];
  double best=cost; fprintf(stderr,"init cost %.1f\n",cost); long acc_far=0; char *bestin=malloc(N); memcpy(bestin,in,N);
  for(long it=0;it<iters;it++){
    double T=T0*pow(T1/T0,(double)it/iters);
    int i=rnd()%m, j=rnd()%nout; int x=R[i], y=out[j];
    // delta: remove x, add y. shared line xy unchanged.
    double d=0;
    for(int k=0;k<K;k++){ int l=pl[x*K+k]; d+=f[load[l]-1]-f[load[l]]; load[l]--; }
    for(int k=0;k<K;k++){ int l=pl[y*K+k]; d+=f[load[l]+1]-f[load[l]]; load[l]++; }
    if(d<=0 || urand()<exp(-d/T)){
      cost+=d; R[i]=y; out[j]=x; in[x]=0; in[y]=1;
      if(cost<best-1e-9){best=cost; memcpy(bestin,in,N);}
    } else {
      for(int k=0;k<K;k++) load[pl[y*K+k]]--;
      for(int k=0;k<K;k++) load[pl[x*K+k]]++;
    }
  }
  printf("p=%d m=%d best=%.3f\n",p,m,best);
  for(int x=0;x<N;x++) if(bestin[x]) printf("%d %d %d\n",ptc[3*x],ptc[3*x+1],ptc[3*x+2]);
  return 0;
}
