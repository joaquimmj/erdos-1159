// local search for large (n,C)-arcs in PG(2,p), p prime. usage: karc p C seconds seed
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
int p,C,N; int *ptl; // ptl[pt*(p+1)+i] = line index
int pts[20000][3];
static unsigned long long rs;
static inline unsigned rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (unsigned)rs;}
int main(int argc,char**argv){p=atoi(argv[1]);C=atoi(argv[2]);double secs=atof(argv[3]);rs=atoll(argv[4])*2654435761ULL+1;
 N=p*p+p+1; int n=0;
 for(int x=0;x<p;x++)for(int y=0;y<p;y++){pts[n][0]=x;pts[n][1]=y;pts[n][2]=1;n++;}
 for(int x=0;x<p;x++){pts[n][0]=x;pts[n][1]=1;pts[n][2]=0;n++;} pts[n][0]=1;pts[n][1]=0;pts[n][2]=0;n++;
 // lines same coordinates as points (dual)
 ptl=malloc(sizeof(int)*N*(p+1)); int *cnt=calloc(N,sizeof(int));
 for(int a=0;a<N;a++){int k=0;for(int b=0;b<N;b++){long s=(long)pts[a][0]*pts[b][0]+(long)pts[a][1]*pts[b][1]+(long)pts[a][2]*pts[b][2];if(s%p==0)ptl[a*(p+1)+k++]=b;}}
 int *load=calloc(N,sizeof(int)); char*in=calloc(N,1); int size=0,best=0; char*bestin=calloc(N,1);
 clock_t t0=clock(); long it=0;
 // conflict-based search: add a random point; if creates overloaded lines, remove random points from them (excluding new), tabu
 int *tabu=calloc(N,sizeof(int));
 while((double)(clock()-t0)/CLOCKS_PER_SEC<secs){ it++;
  int v=-1,bc=1<<30; for(int tr=0;tr<24;tr++){int w=rnd()%N; if(in[w]||tabu[w]>it)continue; int c=0; for(int i=0;i<=p;i++) if(load[ptl[w*(p+1)+i]]>=C) c++; if(c<bc||(c==bc&&(rnd()&1))){bc=c;v=w;}} if(v<0)continue;
  // add v
  in[v]=1;size++; for(int i=0;i<=p;i++)load[ptl[v*(p+1)+i]]++;
  for(int i=0;i<=p;i++){int l=ptl[v*(p+1)+i]; while(load[l]>C){ // remove a random point of A on l other than v
     int cand[64],m=0; for(int j=0;j<=p;j++){int u=ptl[l*(p+1)+j]; if(in[u]&&u!=v)cand[m++]=u;}
     int u=cand[rnd()%m]; in[u]=0;size--; tabu[u]=it+ 5+(rnd()%(p)); for(int k=0;k<=p;k++)load[ptl[u*(p+1)+k]]--; }}
  if(size>best){best=size;memcpy(bestin,in,N);}
 }
 // verify
 memset(load,0,sizeof(int)*N); int mx=0; for(int a=0;a<N;a++)if(bestin[a])for(int i=0;i<=p;i++)load[ptl[a*(p+1)+i]]++;
 for(int l=0;l<N;l++)if(load[l]>mx)mx=load[l];
 printf("p=%d C=%d best=%d ratio=%.3f maxload=%d iters=%ld\n",p,C,best,(double)best/p,mx,it);
 return 0;}
