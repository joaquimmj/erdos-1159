#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int q,N,fr[4],*lt; unsigned char *on;
#define HS (1<<22)
unsigned long long keys[HS]; long long vals[HS];
void addk(unsigned long long k){unsigned long long h=(k*0x9E3779B97F4A7C15ULL)>>42; while(keys[h]&&keys[h]!=k+1)h=(h+1)&(HS-1); keys[h]=k+1; vals[h]++;}
int main(int c,char**v){FILE*f=fopen(v[1],"rb");fread(&q,4,1,f);fread(&N,4,1,f);fread(fr,4,4,f);
 lt=malloc(4L*N*N);on=malloc((long)N*N);fread(lt,4,(long)N*N,f);fread(on,1,(long)N*N,f);
 int pts[7];for(int i=0;i<4;i++)pts[i]=fr[i];
 int isf[100000]={0}; for(int i=0;i<4;i++)isf[fr[i]]=1;
 int tr[35][3],t=0; for(int a=0;a<7;a++)for(int b=a+1;b<7;b++)for(int d=b+1;d<7;d++){tr[t][0]=a;tr[t][1]=b;tr[t][2]=d;t++;}
 for(int x=0;x<N;x++){if(isf[x])continue;pts[4]=x;
  for(int y=x+1;y<N;y++){if(isf[y])continue;pts[5]=y;
   for(int z=y+1;z<N;z++){if(isf[z])continue;pts[6]=z;
    unsigned long long m=0;
    for(int k=0;k<35;k++){int A=pts[tr[k][0]],B=pts[tr[k][1]],C=pts[tr[k][2]]; if(on[(long)lt[(long)A*N+B]*N+C]) m|=1ULL<<k;}
    addk(m);}}}
 for(long h=0;h<HS;h++) if(keys[h]) printf("%llu %lld\n",keys[h]-1,vals[h]);
}
