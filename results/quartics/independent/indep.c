/* independent recheck: direct homogeneous evaluation at every point, per-line popcount */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
int q,NP,P[400][3],W; uint64_t LN[400][8];
int pw(int a,int e){int r=1;while(e--)r=r*a%q;return r;}
int main(int c,char**v){q=atoi(v[1]);
 for(int a=0;a<q;a++)for(int b=0;b<q;b++)for(int d=0;d<q;d++){ /* first nonzero coord = 1 */
  int t[3]={a,b,d},k=0;while(k<3&&!t[k])k++; if(k==3||t[k]!=1)continue; memcpy(P[NP++],t,12);}
 W=(NP+63)/64;
 for(int L=0;L<NP;L++)for(int i=0;i<NP;i++)if((P[L][0]*P[i][0]+P[L][1]*P[i][1]+P[L][2]*P[i][2])%q==0)LN[L][i>>6]|=1ULL<<(i&63);
 /* sanity: each line q+1 points */
 for(int L=0;L<NP;L++){int s=0;for(int w=0;w<W;w++)s+=__builtin_popcountll(LN[L][w]);if(s!=q+1){puts("bad");return 1;}}
 int inv[64];for(int a=1;a<q;a++)inv[a]=pw(a,q-2);
 int reps[64],nr=0;char seen[64]={0};
 for(int l=2;l<q;l++)if(!seen[l]){int m=(1-l+q)%q;int o[6]={l,inv[l],m,inv[m],l*inv[(l-1)%q]%q,(l-1)*inv[l]%q};for(int k=0;k<6;k++)seen[o[k]]=1;reps[nr++]=l;}
 /* monomial table mon[e][p], 15 monomials (i,j,k) */
 int E[15][3],ne=0;for(int i=0;i<=4;i++)for(int j=0;i+j<=4;j++){E[ne][0]=i;E[ne][1]=j;E[ne][2]=4-i-j;ne++;}
 static int mon[15][400];for(int e=0;e<15;e++)for(int p=0;p<NP;p++)mon[e][p]=pw(P[p][0],E[e][0])*pw(P[p][1],E[e][1])%q*pw(P[p][2],E[e][2])%q;
 int idx[5][5];for(int e=0;e<15;e++)idx[E[e][0]][E[e][1]]=e;
 int nuv=q+2; long long njobs=(long long)nr*nuv*q;
 long long hist[400]={0},hits=0,tested=0;
 #pragma omp parallel for schedule(dynamic) reduction(+:hits,tested)
 for(long long job=0;job<njobs;job++){
  int li=job/(nuv*q),r=job%(nuv*q),iuv=r/q,c1=r%q,l=reps[li];
  int u=iuv==0?0:iuv==1?0:1, vv=iuv==0?0:iuv==1?1:iuv-2;
  long long lh[400]={0};
  int cf[15]={0};
  cf[idx[3][1]]=1; cf[idx[2][2]]=(2*q-1-l)%q; cf[idx[1][3]]=l; /* xy(x-y)(x-ly) */
  cf[idx[2][1]]=u; cf[idx[1][2]]=vv; cf[idx[2][0]]=c1;
  for(int c2=0;c2<q;c2++)for(int c3=0;c3<q;c3++)for(int c4=0;c4<q;c4++)for(int c5=0;c5<q;c5++){
   cf[idx[1][1]]=c2;cf[idx[0][2]]=c3;cf[idx[1][0]]=c4;cf[idx[0][1]]=c5;
   int base[400];
   for(int p=0;p<NP;p++){int s=0;for(int e=0;e<15;e++)if(e!=idx[0][0])s+=cf[e]*mon[e][p];base[p]=s%q;}
   for(int c6=0;c6<q;c6++){
    uint64_t Z[8]={0};
    for(int p=0;p<NP;p++)if((base[p]+c6*mon[idx[0][0]][p])%q==0)Z[p>>6]|=1ULL<<(p&63);
    int miss=0,mx=0;
    for(int L=0;L<NP;L++){int s=0;for(int w=0;w<W;w++)s+=__builtin_popcountll(LN[L][w]&Z[w]);if(!s)miss++;if(s>mx)mx=s;}
    lh[miss]++; tested++;
    if(!miss&&mx<=4){hits++;
     #pragma omp critical
     printf("HIT l=%d u=%d v=%d c=%d %d %d %d %d %d\n",l,u,vv,c1,c2,c3,c4,c5,c6);}
   }}
  #pragma omp critical
  for(int i=0;i<400;i++)hist[i]+=lh[i];
 }
 printf("SUMMARY q=%d reps=%d tested=%lld hits=%lld\nMISSHIST(any cap)",q,nr,tested,hits);
 for(int i=0;i<400;i++)if(hist[i])printf(" %d:%lld",i,hist[i]);puts("");}
