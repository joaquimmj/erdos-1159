// exhaustive search for (0,1,4)-sets with >=2 blocks, |S|<=vmax, in PG(2,p), p prime. See dfs014.py for the normalisation.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MP 64
int VEX=0,RR=0; int p,vmax,NP,NL,lam,j0,D[4];
int lpts[MP*MP+MP][MP]; int ldir[MP*MP+MP]; int plines[MP*MP][MP+1]; int tgt[MP*MP+MP];
int cnt[MP*MP+MP]; char inS[MP*MP]; int S[200],ns=0; long long nodes=0; int nfound=0; int foundsz[400];
int md(long long a){a%=p; if(a<0)a+=p; return (int)a;}
int pw(int a,int e){long long r=1,b=md(a);while(e){if(e&1)r=r*b%p;b=b*b%p;e>>=1;}return (int)r;}
int inv(int a){return pw(a,p-2);}
int jof(int l){ if(l==0||l==1) return -1; long long n=md((long long)l*l-l+1); n=n*n%p*n%p; long long d=md((long long)l*l%p*md((long long)(l-1)*(l-1))); return (int)(n*inv((int)d)%p);}
// projective coords of affine pt i=(x,y,1); direction d: slope d -> (1,d,0), vertical d==p -> (0,1,0)
void pc(int i,int*v){v[0]=i/p;v[1]=i%p;v[2]=1;}
void dc(int d,int*v){ if(d==p){v[0]=0;v[1]=1;v[2]=0;} else {v[0]=1;v[1]=d;v[2]=0;} }
int br(int*a,int*b,int k){int i=(k==0)?1:0,j=(k==2)?1:2; return md((long long)a[i]*b[j]-(long long)a[j]*b[i]);}
int jpts(int P[4][3]){ for(int k=0;k<3;k++){ int ac=br(P[0],P[2],k),bd=br(P[1],P[3],k),ad=br(P[0],P[3],k),bc=br(P[1],P[2],k); if(ac&&bd&&ad&&bc&&br(P[0],P[1],k)){ int l=(int)((long long)ac*bd%p*inv((int)((long long)ad*bc%p))%p); return jof(l);} } return -2; }
int blockok(int l){ int P[4][3],k=0; for(int t=0;t<p;t++){int x=lpts[l][t]; if(inS[x]) pc(x,P[k++]);} if(tgt[l]==3) dc(ldir[l],P[k++]); if(k!=4){fprintf(stderr,"bad block\n");exit(1);} int j=jpts(P); if(j<0){fprintf(stderr,"degenerate j\n");exit(1);} return j>=j0; }
int add(int x){ inS[x]=1; S[ns++]=x; int ok=1; for(int t=0;t<=p;t++){int l=plines[x][t]; if(++cnt[l]>tgt[l]) ok=0;} return ok; }
void rem(int x){ inS[x]=0; ns--; for(int t=0;t<=p;t++) cnt[plines[x][t]]--; }
int bcount(int s){ int b=0; for(int t=0;t<=p;t++){int l=plines[s][t]; if(tgt[l]==3 || cnt[l]>=2) b++;} return b; }
int spt(int l){ for(int t=0;t<p;t++){int x=lpts[l][t]; if(inS[x]) return x;} return -1; }
int forb(int x){ for(int t=0;t<=p;t++){int l=plines[x][t]; if(cnt[l]>=tgt[l]) return 1; if(VEX && tgt[l]==4 && cnt[l]==1){ if(bcount(spt(l))>=RR) return 1; } } return 0; }
double binom(int n,int k){ if(k<0||k>n) return 0; double r=1; for(int i=0;i<k;i++) r=r*(n-i)/(i+1); return r; }
char seen[MP*MP+MP];
void dfs(){
  nodes++;
  if(ns>vmax-4) return;
  if(VEX){ for(int i=0;i<ns;i++){ int sp=S[i]; int b=0,tf=0; for(int t=0;t<=p;t++){int l=plines[sp][t]; if(tgt[l]==3||cnt[l]>=2) b++; else { int av=0; for(int u=0;u<p;u++){int x=lpts[l][u]; if(!inS[x]&&!forb(x)) av++;} if(av<3) tf++; } } if(b>RR || tf>p+1-RR) return; }
    int dl[4]={0,0,0,0}; for(int l=0;l<NL;l++) if(tgt[l]==3 && cnt[l]>0){ int d=ldir[l]; int k=(d==p)?0:(d==0)?1:(d==1)?2:3; if(++dl[k]>RR-1) return; } }
  int bl=-1,bneed=0,bav[MP],bn=0; double bc=1e300;
  int touched[4000],nt=0;
  for(int i=0;i<ns;i++) for(int t=0;t<=p;t++){ int l=plines[S[i]][t]; if(seen[l]) continue; seen[l]=1; touched[nt++]=l; }
  int dead=0;
  for(int a=0;a<nt && !dead;a++){ int l=touched[a]; int c=cnt[l];
    if(c==tgt[l]) continue; if(tgt[l]==4 && c==1) continue;
    int need=tgt[l]-c, av[MP], n=0; for(int t=0;t<p;t++){int x=lpts[l][t]; if(!inS[x] && !forb(x)) av[n++]=x;}
    double nc=binom(n,need); if(nc==0){dead=1;break;}
    if(nc<bc){bc=nc;bl=l;bneed=need;bn=n;memcpy(bav,av,sizeof(int)*n);} }
  for(int a=0;a<nt;a++) seen[touched[a]]=0;
  if(dead) return;
  if(bl<0){ if(VEX && ns!=VEX-4) return; foundsz[ns+4]++; nfound++; printf("FOUND p=%d lam=%d v=%d :",p,lam,ns+4); for(int i=0;i<ns;i++) printf(" %d",S[i]); printf("\n"); fflush(stdout); return; }
  if(ns+bneed>vmax-4) return;
  int idx[4]; for(int i=0;i<bneed;i++) idx[i]=i;
  while(1){
    int ok=1,na=0,added[4];
    for(int i=0;i<bneed;i++){ int x=bav[idx[i]]; if(forb(x)){ok=0;break;} added[na++]=x; if(!add(x)){ok=0;break;} }
    if(ok){ for(int i=0;i<na && ok;i++) for(int t=0;t<=p;t++){int l=plines[added[i]][t]; if(cnt[l]==tgt[l] && !blockok(l)){ok=0;break;}} }
    if(ok) dfs();
    for(int i=na-1;i>=0;i--) rem(added[i]);
    // next combination
    int i=bneed-1; while(i>=0 && idx[i]==bn-bneed+i) i--; if(i<0) break; idx[i]++; for(int k=i+1;k<bneed;k++) idx[k]=idx[k-1]+1;
  }
}
int main(int argc,char**argv){
  p=atoi(argv[1]); vmax=atoi(argv[2]); if(vmax<0){VEX=-vmax; vmax=VEX; RR=(VEX-1)/3;} NP=p*p; NL=p*p+p;
  int nl=0;
  for(int m=0;m<p;m++) for(int c=0;c<p;c++){ for(int x=0;x<p;x++) lpts[nl][x]=x*p+md((long long)m*x+c); ldir[nl]=m; nl++; }
  for(int c=0;c<p;c++){ for(int y=0;y<p;y++) lpts[nl][y]=c*p+y; ldir[nl]=p; nl++; }
  int deg[MP*MP]; memset(deg,0,sizeof deg);
  for(int l=0;l<NL;l++) for(int t=0;t<p;t++){int x=lpts[l][t]; plines[x][deg[x]++]=l;}
  // lambda list: one per j-class, or given
  int lams[MP],nlam=0;
  if(argc>3){ for(int i=3;i<argc;i++) lams[nlam++]=atoi(argv[i]); }
  else { char js[MP]; memset(js,0,sizeof js); for(int l=2;l<p;l++){int j=jof(l); if(!js[j]){js[j]=1; lams[nlam++]=l;}} }
  for(int a=0;a<nlam;a++){
    lam=lams[a]; j0=jof(lam);
    for(int l=0;l<NL;l++){ int d=ldir[l]; tgt[l]=(d==p||d==0||d==1||d==lam)?3:4; cnt[l]=0; }
    memset(inS,0,sizeof inS); ns=0; long long n0=nodes;
    add(0); add(1); dfs(); rem(1); rem(0);
    printf("p=%d lam=%d j=%d nodes=%lld\n",p,lam,j0,nodes-n0); fflush(stdout);
  }
  printf("DONE p=%d vmax=%d found=%d sizes:",p,vmax,nfound); for(int v=0;v<400;v++) if(foundsz[v]) printf(" %d(x%d)",v,foundsz[v]); printf("\n");
}
