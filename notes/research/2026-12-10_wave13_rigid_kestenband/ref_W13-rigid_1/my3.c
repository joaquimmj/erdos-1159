#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int q,N,K,C=4;
int pt[100][3]; int L[100][12]; int PL[100][12]; int nL[100],nP[100];
int add_[16][16],mul_[16][16];
int load[100],und[100],st[100],ss=0;
double all[100],mn[100],wa[100],wm[100]; long long leaves=0,nodes=0;
int norm(int*v){int i=0;while(i<3&&v[i]==0)i++; if(i==3)return 0; int inv=0; for(int t=1;t<q;t++) if(mul_[v[i]][t]==1)inv=t; for(int j=0;j<3;j++) v[j]=mul_[v[j]][inv]; return 1;}
int find(int*v){int w[3]={v[0],v[1],v[2]}; norm(w); for(int i=0;i<N;i++) if(pt[i][0]==w[0]&&pt[i][1]==w[1]&&pt[i][2]==w[2]) return i; return -1;}
double bn(int n,int k){if(k<0||n<k)return 0;double r=1;for(int i=0;i<k;i++)r=r*(n-i)/(i+1);return r;}
void leaf(){ leaves++; int s=ss; int m=1;
 for(int p=0;p<N&&m;p++) if(st[p]==1){int t=0; for(int j=0;j<K;j++) if(load[PL[p][j]]==1){t=1;break;} if(!t)m=0;}
 double bad=0; for(int l=0;l<N;l++){int x=load[l]; bad+=bn(x,3)*(s-x)+bn(x,4);} double fr=24*(bn(s,4)-bad);
 all[s]++; wa[s]+=1/fr; if(m){mn[s]++; wm[s]+=1/fr;} }
void set(int p,int v){st[p]=v; for(int j=0;j<K;j++){int l=PL[p][j]; und[l]--; if(v==1)load[l]++;} if(v==1)ss++;}
void uns(int p){int v=st[p]; st[p]=0; for(int j=0;j<K;j++){int l=PL[p][j]; und[l]++; if(v==1)load[l]--;} if(v==1)ss--;}
void dfs(int p0){ nodes++;
 int best=-1,bu=1000; for(int l=0;l<N;l++) if(load[l]==0 && und[l]<bu){bu=und[l];best=l;}
 int p=-1;
 if(best>=0){ if(bu==0) return; for(int j=K-1;j>=0;j--){int x=L[best][j]; if(!st[x]){p=x;break;}} }
 else { for(int x=N-1;x>=0;x--) if(!st[x]){p=x;break;} if(p<0){leaf();return;} }
 int okin=1; for(int j=0;j<K;j++) if(load[PL[p][j]]>=C) okin=0;
 int okout=1; for(int j=0;j<K;j++){int l=PL[p][j]; if(load[l]==0&&und[l]==1) okout=0;}
 if(okout){ set(p,2); dfs(0); uns(p);} 
 if(okin){ set(p,1); dfs(0); uns(p);} }
int main(int c,char**a){ q=atoi(a[1]); K=q+1;
 if(q==8){ for(int x=0;x<8;x++)for(int y=0;y<8;y++){ add_[x][y]=x^y; int r=0,aa=x,b=y; for(int i=0;i<3;i++){ if(b>>i&1) r^=aa<<i;} for(int d=4;d>=3;d--) if(r>>d&1) r^=0xB<<(d-3); mul_[x][y]=r;} }
 else for(int x=0;x<q;x++)for(int y=0;y<q;y++){add_[x][y]=(x+y)%q; mul_[x][y]=(x*y)%q;}
 N=0; for(int x=0;x<q;x++)for(int y=0;y<q;y++)for(int z=0;z<q;z++){int v[3]={x,y,z}; if(!norm(v))continue; if(v[0]==x&&v[1]==y&&v[2]==z){pt[N][0]=x;pt[N][1]=y;pt[N][2]=z;N++;}}
 for(int l=0;l<N;l++){ nL[l]=0; for(int p=0;p<N;p++){ int s=0; for(int j=0;j<3;j++) s=add_[s][mul_[pt[l][j]][pt[p][j]]]; if(s==0){ L[l][nL[l]++]=p; PL[p][nP[p]++]=l; } } }
 for(int l=0;l<N;l++) if(nL[l]!=K||nP[l]!=K){printf("bad plane\n");return 1;}
 for(int l=0;l<N;l++){load[l]=0;und[l]=K;}
 int f[4][3]={{1,0,0},{0,1,0},{0,0,1},{1,1,1}};
 for(int i=0;i<4;i++){int p=find(f[i]); set(p,1);} 
 dfs(0);
 printf("# q=%d N=%d leaves=%lld nodes=%lld\n",q,N,leaves,nodes);
 for(int s=0;s<N;s++) if(all[s]>0) printf("%d %.0f %.0f %.12g %.12g\n",s,all[s],mn[s],wa[s],wm[s]);
}
