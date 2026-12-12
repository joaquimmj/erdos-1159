#include <stdio.h>
#include <stdlib.h>
int main(int a,char**v){int p=atoi(v[1]),C=atoi(v[2]);unsigned L[64];int n=0;
for(int m=0;m<p;m++)for(int t=0;t<p;t++){unsigned b=0;for(int x=0;x<p;x++)b|=1u<<(x*p+(m*x+t)%p);L[n++]=b;}
for(int c=0;c<p;c++){unsigned b=0;for(int y=0;y<p;y++)b|=1u<<(c*p+y);L[n++]=b;}
long cnt=0;unsigned N=1u<<(p*p);
for(unsigned S=0;S<N;S++){int ok=1;for(int i=0;i<n;i++){int k=__builtin_popcount(S&L[i]);if(k<1||k>C){ok=0;break;}}if(ok)cnt++;}
printf("p=%d C=%d count=%ld\n",p,C,cnt);}
