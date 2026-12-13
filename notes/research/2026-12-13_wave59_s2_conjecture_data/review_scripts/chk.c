// verify blocking set with max load in PG(2,p), p prime. input: p file (x y z per line)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
long p; long inv(long a){long r=1,e=p-2;a%=p;while(e){if(e&1)r=r*a%p;a=a*a%p;e>>=1;}return r;}
long idx(long a,long b,long c){ // normalized index of projective triple
  a=((a%p)+p)%p;b=((b%p)+p)%p;c=((c%p)+p)%p;
  if(c){long i=inv(c);return (a*i%p)*p+(b*i%p);} if(b){long i=inv(b);return p*p+(a*i%p);} if(a) return p*p+p; return -1;}
int main(int argc,char**argv){p=atol(argv[1]);FILE*f=fopen(argv[2],"r");long N=p*p+p+1;
 char*seen=calloc(N,1);int*load=calloc(N,sizeof(int));long x,y,z,s=0,dup=0;char buf[256];
 while(fgets(buf,256,f)){ if(buf[0]=='#')continue; if(sscanf(buf,"%ld %ld %ld",&x,&y,&z)!=3)continue; long i=idx(x,y,z); if(i<0)continue; if(seen[i]){dup++;continue;} seen[i]=1;s++;
   // lines through (x,y,z): vectors orthogonal; basis u,v of orthogonal complement
   x=((x%p)+p)%p;y=((y%p)+p)%p;z=((z%p)+p)%p; long u[3],v[3];
   if(z){ u[0]=z;u[1]=0;u[2]=(p-x)%p; v[0]=0;v[1]=z;v[2]=(p-y)%p;} else if(y){u[0]=y;u[1]=(p-x)%p;u[2]=0; v[0]=0;v[1]=0;v[2]=1;} else {u[0]=0;u[1]=1;u[2]=0;v[0]=0;v[1]=0;v[2]=1;}
   load[idx(v[0],v[1],v[2])]++; for(long t=0;t<p;t++) load[idx(u[0]+t*v[0],u[1]+t*v[1],u[2]+t*v[2])]++; }
 int mn=1<<30,mx=0; for(long L=0;L<N;L++){if(load[L]<mn)mn=load[L];if(load[L]>mx)mx=load[L];}
 printf("p=%ld s=%ld dup=%ld minload=%d maxload=%d %s\n",p,s,dup,mn,mx,argv[2]);}
