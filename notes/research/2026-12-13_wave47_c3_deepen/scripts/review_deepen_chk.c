/* Independent re-check (reviewer): ternary code C of PG(2,9), GF(9)=F3[x]/(x^2-x-1).
   mode U W: unnormalised exhaustive enumeration of all words of weight <= W (W odd, K=(W-1)/2 per info set, no phase 3)
   mode F W: frame-normalised enumeration of words of weight 12..W (W even), random frame, phases 1-3. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned __int128 u128;
typedef struct { u128 a, b; } V; /* a: coords ==1, b: coords ==2 */
#define NP 91
static int gadd(int u,int v){return ((u%3+v%3)%3)+3*((u/3+v/3)%3);}
static int gmul(int u,int v){int a=u%3,b=u/3,c=v%3,d=v/3; /* (a+bx)(c+dx), x^2=x+1 */
  int c0=a*c+b*d, c1=a*d+b*c+b*d; return (c0%3)+3*(c1%3);}
static int P[NP][3], np=0, INC[NP][NP];
static int inv9(int u){for(int v=1;v<9;v++) if(gmul(u,v)==1) return v; return -1;}
static uint64_t rs=88172645463325252ULL; static uint64_t rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static int Gm[NP][NP]; /* generator rows = lines */
static int rref(int M[][NP], int rows, const int *order, int ncol, int *piv){ /* in place on columns order[0..ncol) */
  int r=0; for(int ci=0;ci<ncol && r<rows;ci++){int c=order[ci]; int pr=-1; for(int i=r;i<rows;i++) if(M[i][c]){pr=i;break;}
    if(pr<0) continue; for(int j=0;j<NP;j++){int t=M[r][j];M[r][j]=M[pr][j];M[pr][j]=t;}
    if(M[r][c]==2) for(int j=0;j<NP;j++) M[r][j]=(2*M[r][j])%3;
    for(int i=0;i<rows;i++) if(i!=r && M[i][c]){int f=M[i][c]; for(int j=0;j<NP;j++) M[i][j]=((M[i][j]-f*M[r][j])%3+3)%3;}
    piv[r]=c; r++;} return r;}
static V tov(int *row){V v={0,0}; for(int j=0;j<NP;j++){if(row[j]==1)v.a|=(u128)1<<j; else if(row[j]==2) v.b|=(u128)1<<j;} return v;}
static inline V add(V x,V y){V z; u128 x0=~(x.a|x.b), y0=~(y.a|y.b);
  z.a=(x.a&y0)|(y.a&x0)|(x.b&y.b); z.b=(x.b&y0)|(y.b&x0)|(x.a&y.a); return z;}
static inline V neg(V x){V z={x.b,x.a};return z;}
static inline int wt(V x){u128 s=x.a|x.b; return __builtin_popcountll((uint64_t)s)+__builtin_popcountll((uint64_t)(s>>64));}
static int K; static V Gs[2][NP]; static int fix[2][2]; static int WMAX, KM; static long long cnt[NP+1], nodes;
static int FR[4]; static int mode;
#define MAXH 100000
static V hits[MAXH]; static int nh=0;
static V canon(V x){ /* scale so the lowest nonzero coordinate is 1 */
  u128 s=x.a|x.b; u128 low=s&(~s+1); if(x.b&low) return neg(x); return x;}
static void rec(V x){int w=wt(x); if(w>WMAX) return; if(mode=='F'){ if(w<12) return;
    for(int j=0;j<4;j++){u128 m=(u128)1<<FR[j]; if(!((x.a|x.b)&m)) return;} }
  if(w==0) return;
  cnt[w]++; V c=canon(x); for(int i=0;i<nh;i++) if(hits[i].a==c.a&&hits[i].b==c.b) return; if(nh<MAXH) hits[nh++]=c;}
static void dfs(int s,int start,int left,V acc){
  for(int i=start;i<K;i++){ if(i==fix[s][0]||i==fix[s][1]) continue; V r=Gs[s][i];
    for(int t=0;t<2;t++){V x=add(acc,t?neg(r):r); nodes++; rec(x); if(left>1) dfs(s,i+1,left-1,x);} } }
static V SB[NP]; static int ks;
static void p3(int i,V acc){ if(i==ks){ rec(acc); return;} p3(i+1,acc); V x=add(acc,SB[i]); p3(i+1,x); p3(i+1,add(x,SB[i])); }
int main(int argc,char**argv){
  mode=argv[1][0]; WMAX=atoi(argv[2]); rs^=(uint64_t)atoll(argv[3])*0x9E3779B97F4A7C15ULL; for(int i=0;i<20;i++)rnd();
  /* self-test add */
  for(int u=0;u<3;u++)for(int v=0;v<3;v++){V x={u==1,u==2},y={v==1,v==2}; V z=add(x,y); int w=(u+v)%3; if((int)z.a!=(w==1)||(int)z.b!=(w==2)){printf("addbug\n");return 1;}}
  for(int a=0;a<9;a++)for(int b=0;b<9;b++)for(int c=0;c<9;c++){int v[3]={a,b,c}; int f=-1; for(int j=0;j<3;j++) if(v[j]){f=v[j];break;}
    if(f!=1) continue; P[np][0]=a;P[np][1]=b;P[np][2]=c;np++;}
  if(np!=NP){printf("np %d\n",np);return 1;}
  for(int l=0;l<NP;l++)for(int p=0;p<NP;p++){int s=0; for(int j=0;j<3;j++) s=gadd(s,gmul(P[l][j],P[p][j])); INC[l][p]=(s==0);}
  for(int l=0;l<NP;l++){int c=0; for(int p=0;p<NP;p++) c+=INC[l][p]; if(c!=10){printf("bad line\n");return 1;}}
  for(int a=0;a<NP;a++)for(int b=a+1;b<NP;b++){int c=0; for(int p=0;p<NP;p++) c+=INC[a][p]&&INC[b][p]; if(c!=1){printf("bad pair\n");return 1;}}
  /* full rank */
  static int M[NP][NP]; int ord[NP],piv[NP]; for(int i=0;i<NP;i++)ord[i]=i;
  memcpy(M,INC,sizeof M); K=rref(M,NP,ord,NP,piv); printf("rank C = %d\n",K);
  for(int i=0;i<K;i++) memcpy(Gm[i],M[i],sizeof(int)*NP);
  /* random frame */
  if(mode=='F'){ for(;;){ for(int j=0;j<4;j++) FR[j]=rnd()%NP; int ok=1;
      for(int a=0;a<4;a++)for(int b=a+1;b<4;b++) if(FR[a]==FR[b]) ok=0;
      if(ok) for(int a=0;a<4;a++)for(int b=a+1;b<4;b++)for(int c=b+1;c<4;c++)for(int l=0;l<NP;l++) if(INC[l][FR[a]]&&INC[l][FR[b]]&&INC[l][FR[c]]) ok=0;
      if(ok) break;} printf("frame %d %d %d %d\n",FR[0],FR[1],FR[2],FR[3]); }
  int I[2][NP]; int inI1[NP];
  for(;;){ int perm[NP]; for(int i=0;i<NP;i++)perm[i]=i; for(int i=NP-1;i>0;i--){int j=rnd()%(i+1);int t=perm[i];perm[i]=perm[j];perm[j]=t;}
    int o[NP],n=0; if(mode=='F'){o[n++]=FR[0];o[n++]=FR[3];}
    for(int i=0;i<NP;i++){int c=perm[i]; if(mode=='F'&&(c==FR[0]||c==FR[1]||c==FR[2]||c==FR[3])) continue; o[n++]=c;}
    memcpy(M,Gm,sizeof M); int r=rref(M,K,o,n,piv); if(r!=K) continue; memset(inI1,0,sizeof inI1);
    for(int i=0;i<K;i++){I[0][i]=piv[i]; inI1[piv[i]]=1;}
    if(mode=='F'&&(!inI1[FR[0]]||!inI1[FR[3]])) continue;
    int o2[NP],n2=0; if(mode=='F'){o2[n2++]=FR[1];o2[n2++]=FR[2];}
    for(int i=0;i<n;i++) if(!inI1[o[i]] && !(mode=='F'&&(o[i]==FR[1]||o[i]==FR[2]))) o2[n2++]=o[i];
    memcpy(M,Gm,sizeof M); r=rref(M,K,o2,n2,piv); if(r!=K) continue;
    for(int i=0;i<K;i++) I[1][i]=piv[i];
    int ok=1; if(mode=='F'){int h1=0,h2=0; for(int i=0;i<K;i++){if(I[1][i]==FR[1])h1=1; if(I[1][i]==FR[2])h2=1;} ok=h1&&h2;}
    if(ok) break; }
  for(int s=0;s<2;s++){ memcpy(M,Gm,sizeof M); int r=rref(M,K,I[s],K,piv);
    for(int i=0;i<K;i++){ /* row i has pivot piv[i] */ int pos=-1; for(int j=0;j<K;j++) if(I[s][j]==piv[i]) pos=j;
      for(int j=0;j<K;j++) if(M[i][I[s][j]]!=(j==pos)){printf("sys fail\n");return 1;}
      Gs[s][pos]=tov(M[i]); } (void)r; }
  int inR[NP]; for(int i=0;i<NP;i++) inR[i]=1; for(int s=0;s<2;s++) for(int i=0;i<K;i++) inR[I[s][i]]=0;
  int Rl[NP],nr=0; for(int i=0;i<NP;i++) if(inR[i]) Rl[nr++]=i;
  fix[0][0]=fix[0][1]=fix[1][0]=fix[1][1]=-1;
  if(mode=='F') for(int s=0;s<2;s++) for(int j=0;j<K;j++){ int c=I[s][j]; if(s==0&&c==FR[0])fix[0][0]=j; if(s==0&&c==FR[3])fix[0][1]=j; if(s==1&&c==FR[1])fix[1][0]=j; if(s==1&&c==FR[2])fix[1][1]=j;}
  V z={0,0};
  if(mode=='U'){ KM=(WMAX-1)/2; printf("U: W=%d K/side=%d |R|=%d\n",WMAX,KM,nr);
    for(int s=0;s<2;s++){ nodes=0; dfs(s,0,KM,z); printf("phase %d nodes %lld\n",s+1,nodes);} }
  else { KM=(WMAX-2)/2; printf("F: W=%d K/side=%d |R|=%d\n",WMAX,KM,nr);
    for(int s=0;s<2;s++){ nodes=0; V b=Gs[s][fix[s][0]]; for(int t=0;t<2;t++){V x=add(b,t?neg(Gs[s][fix[s][1]]):Gs[s][fix[s][1]]); nodes++; rec(x); dfs(s,0,KM-2,x);} printf("phase %d nodes %lld\n",s+1,nodes);}
    /* subcode vanishing on R: rref with R columns first */
    int o[NP],n=0; for(int i=0;i<nr;i++)o[n++]=Rl[i]; for(int i=0;i<NP;i++) if(!inR[i]) o[n++]=i;
    memcpy(M,Gm,sizeof M); int rR=0; { int tmp[NP]; rR=rref(M,K,Rl,nr,tmp);} (void)o;
    ks=0; for(int i=rR;i<K;i++){ for(int j=0;j<nr;j++) if(M[i][Rl[j]]){printf("subcode fail\n");return 1;} SB[ks++]=tov(M[i]); }
    /* rows rR..K-1 after partial rref might not be independent? they are: full matrix had rank K */
    printf("rank on R %d, subcode dim %d\n",rR,ks); p3(0,z); }
  for(int w=1;w<=WMAX;w++) if(cnt[w]) printf("raw count weight %d: %lld\n",w,cnt[w]);
  /* classify distinct-up-to-scalar hits */
  int tl=0,tdiff=0,tsum=0,toth=0; int byw[NP+1][4]; memset(byw,0,sizeof byw);
  for(int h=0;h<nh;h++){ V x=hits[h]; int ty=3;
    for(int a=0;a<NP&&ty==3;a++){ V la=canon(tov(INC[a])); if(la.a==x.a&&la.b==x.b){ty=0;break;}
      for(int b=0;b<NP;b++) if(b!=a){ V lb=tov(INC[b]); V d=canon(add(tov(INC[a]),neg(lb))), sm=canon(add(tov(INC[a]),lb));
        if(d.a==x.a&&d.b==x.b){ty=1;break;} if(sm.a==x.a&&sm.b==x.b){ty=2;break;} } }
    byw[wt(x)][ty]++; }
  for(int w=1;w<=WMAX;w++) if(byw[w][0]+byw[w][1]+byw[w][2]+byw[w][3]) printf("weight %d up to scalar: line %d, l1-l2 %d, l1+l2 %d, OTHER %d\n",w,byw[w][0],byw[w][1],byw[w][2],byw[w][3]);
  return 0; }
