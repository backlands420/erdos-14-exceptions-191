// Erdos #14 finite version: E(N)=min_{A subset [1,N-1]} #{1<=n<=N : r_A(n) != 1}, r counts unordered pairs a<=b.
// usage: e14 N T  -> searches for A with < T exceptions; prints witness if found, else "NONE".
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int N,T; static int r[1024]; static int ch[512],nc; static long long nodes;
static int over; // #{m in (k+1..N] : r[m]>=2} maintained relative to current k
static int found=0; static int D=22,P=1,ID=0; static long long pref=0; static int best[512],bn;
static void dfs(int k,int exc){
  // memberships of 1..k-1 decided; exc counts finalized exceptions among 1..k ; over counts r>=2 among k+1..N
  nodes++;
  if(exc+over>=T) return;
  if(k==D){ if((pref++)%P!=ID) return; }
  if(k==N){ found=1; bn=nc; memcpy(best,ch,nc*sizeof(int)); return; }
  // decide k. after deciding, n=k+1 finalized.
  for(int take=1;take>=0 && !found;take--){
    int addover=0; int changed[512],ncg=0;
    if(take){
      for(int i=0;i<nc;i++){int s=ch[i]+k; if(s>N)break; r[s]++; changed[ncg++]=s; if(r[s]==2) addover++;}
      if(2*k<=N){r[2*k]++; changed[ncg++]=2*k; if(r[2*k]==2) addover++;}
      ch[nc++]=k;
    }
    over+=addover;
    // finalize n=k+1
    int m=k+1; int e=(r[m]!=1); int wasover=(r[m]>=2);
    over-=wasover;
    dfs(k+1,exc+e);
    over+=wasover;
    over-=addover;
    if(take){ nc--; for(int i=0;i<ncg;i++) r[changed[i]]--; }
  }
}
int main(int argc,char**argv){
  N=atoi(argv[1]); T=atoi(argv[2]); if(argc>4){P=atoi(argv[3]);ID=atoi(argv[4]);} if(argc>5)D=atoi(argv[5]);
  memset(r,0,sizeof r); nc=0; over=0;
  // n=1 always exception; start deciding k=1, exc=1
  dfs(1,1);
  if(found){printf("N=%d T=%d FOUND A=",N,T); for(int i=0;i<bn;i++)printf("%d%s",best[i],i+1<bn?",":""); printf(" nodes=%lld\n",nodes);}
  else printf("N=%d T=%d NONE nodes=%lld\n",N,T,nodes);
}
