// Enumerate all conics Q = a x^2 + b y^2 + d xy + e yz + g xz + f z^2 over GF(q) (not f z^2 alone)
// in the ARRANGEMENT plane (whose points are vertices = secant lines). weight = sum k_v over vertices on Q.
// input file: q, add table, mul table, nv, then nv lines: x y z k
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int q, A[32][32], M[32][32], NEG[32], INV[32];
int nv, V[4000][3], K[4000];
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); int thr=atoi(argv[2]);
  fscanf(f,"%d",&q);
  for(int i=0;i<q;i++)for(int j=0;j<q;j++)fscanf(f,"%d",&A[i][j]);
  for(int i=0;i<q;i++)for(int j=0;j<q;j++)fscanf(f,"%d",&M[i][j]);
  fscanf(f,"%d",&nv); for(int i=0;i<nv;i++)fscanf(f,"%d %d %d %d",&V[i][0],&V[i][1],&V[i][2],&K[i]);
  for(int i=0;i<q;i++)for(int j=0;j<q;j++){ if(A[i][j]==0)NEG[i]=j; if(M[i][j]==1)INV[i]=j;}
  static int mono[4000][6];
  for(int i=0;i<nv;i++){int x=V[i][0],y=V[i][1],z=V[i][2];
    mono[i][0]=M[x][x];mono[i][1]=M[y][y];mono[i][2]=M[x][y];mono[i][3]=M[y][z];mono[i][4]=M[x][z];mono[i][5]=M[z][z];}
  long hist3[20000]={0}, hist2[20000]={0}; int best3=0,best2=0;
  int c[5];
  for(int lead=0;lead<5;lead++){
    // c[lead]=1, c[<lead]=0, c[>lead] free
    int nfree=4-lead; long tot=1; for(int i=0;i<nfree;i++) tot*=q;
    for(long t=0;t<tot;t++){
      long tt=t; for(int i=0;i<5;i++) c[i]=0; c[lead]=1;
      for(int i=lead+1;i<5;i++){c[i]=tt%q; tt/=q;}
      int bucket[32]={0}; int base=0;
      for(int v=0;v<nv;v++){
        int r=0; for(int i=0;i<5;i++) r=A[r][M[c[i]][mono[v][i]]];
        int z2=mono[v][5];
        if(z2==0){ if(r==0) base+=K[v]; }
        else { int ff=M[NEG[r]][INV[z2]]; bucket[ff]+=K[v]; }
      }
      for(int ff=0;ff<q;ff++){
        int w=base+bucket[ff];
        // rank: symmetric matrix [[a,d/2,g/2],[d/2,b,e/2],[g/2,e/2,f]] ; use 4*det = 4abf + d e g - a e^2 - b g^2 - f d^2  (char!=2)
        int a=c[0],b=c[1],d=c[2],e=c[3],g=c[4];
        int t1=M[M[M[4%q==0?0:(4%q)][a]][b]][ff]; // 4abf ; careful 4 mod p as field elt only for prime fields
        (void)t1;
        // compute det via generic: det*4 = 4abf + deg - ae^2 - bg^2 - fd^2 ; '4' = 1+1+1+1 in field
        int one=1, two=A[one][one], four=A[two][two];
        int D=M[M[M[four][a]][b]][ff]; D=A[D][M[M[d][e]][g]];
        D=A[D][NEG[M[a][M[e][e]]]]; D=A[D][NEG[M[b][M[g][g]]]]; D=A[D][NEG[M[ff][M[d][d]]]];
        if(D!=0){ hist3[w]++; if(w>best3)best3=w; if(w>=thr){ printf("R3 w=%d coef %d %d %d %d %d %d\n",w,a,b,d,e,g,ff);} }
        else { hist2[w]++; if(w>best2)best2=w; }
      }
    }
  }
  {double s0=0,s1=0,s2=0; for(int w=0;w<20000;w++){s0+=hist3[w];s1+=(double)w*hist3[w];s2+=(double)w*w*hist3[w];} double mu=s1/s0; printf("rank3 conics %.0f mean %.2f sd %.2f\n",s0,mu,sqrt(s2/s0-mu*mu));}
  printf("best rank3 %d  best degenerate %d\n",best3,best2);
  printf("hist rank3 (w:count) top: "); int shown=0; for(int w=19999;w>=0&&shown<12;w--) if(hist3[w]){printf("%d:%ld ",w,hist3[w]);shown++;} printf("\n");
  return 0;
}
