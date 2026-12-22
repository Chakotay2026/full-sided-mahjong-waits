// reads "N c1..cN" lines, prints full? minimal? straight from the definitions (single-meld removal; brute.cpp tests the general definition)
#include <cstdio>
#include <map>
#include <vector>
using namespace std; typedef vector<int> W; int N; map<W,bool> memo;
bool meld(W&c,int i){ while(i<N&&!c[i])i++; if(i==N)return true; W k(c.begin()+i,c.end()); auto f=memo.find(k); if(f!=memo.end())return f->second; bool r=false;
 if(c[i]>=3){c[i]-=3;r=meld(c,i);c[i]+=3;}
 if(!r&&i+2<N&&c[i+1]&&c[i+2]){c[i]--;c[i+1]--;c[i+2]--;r=meld(c,i);c[i]++;c[i+1]++;c[i+2]++;}
 return memo[k]=r;}
bool full(W&c){for(int i=0;i<N;i++){c[i]++;bool w=false;for(int j=0;j<N&&!w;j++)if(c[j]>=2){c[j]-=2;w=meld(c,0);c[j]+=2;}c[i]--;if(!w)return false;}return true;}
int main(){while(scanf("%d",&N)==1){memo.clear();W c(N);for(int&x:c)scanf("%d",&x);bool f=full(c),m=f;
 for(int k=0;k<N&&m;k++){if(c[k]>=3){c[k]-=3;if(full(c))m=false;c[k]+=3;}
  if(m&&k+2<N&&c[k]&&c[k+1]&&c[k+2]){c[k]--;c[k+1]--;c[k+2]--;if(full(c))m=false;c[k]++;c[k+1]++;c[k+2]++;}}
 printf("%d %d\n",f,m);}}
