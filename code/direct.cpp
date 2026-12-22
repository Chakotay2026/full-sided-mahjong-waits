// Third implementation: no automaton. Win test = for each pair, forced mod-3 left-to-right scan (paper Prop 3.6).
#include <bits/stdc++.h>
using namespace std;
static bool meld(const int*c,int N){int a=0,b=0;for(int k=0;k<N;k++){int r=c[k]-a-b;if(r<0)return false;int d=r%3;a=b;b=d;}return a==0&&b==0;}
static bool win(int*c,int N){for(int j=0;j<N;j++)if(c[j]>=2){c[j]-=2;bool w=meld(c,N);c[j]+=2;if(w)return true;}return false;}
static bool full(int*c,int N){for(int i=0;i<N;i++){c[i]++;bool w=win(c,N);c[i]--;if(!w)return false;}return true;}
static bool minimal(int*c,int N){if(!full(c,N))return false;
 for(int k=0;k<N;k++)if(c[k]>=3){c[k]-=3;bool f=full(c,N);c[k]+=3;if(f)return false;}
 for(int k=0;k+2<N;k++)if(c[k]&&c[k+1]&&c[k+2]){for(int i=0;i<3;i++)c[k+i]--;bool f=full(c,N);for(int i=0;i<3;i++)c[k+i]++;if(f)return false;}return true;}
int main(int ac,char**av){
 if(ac>1&&string(av[1])=="check"){string s;int ok=0,bad=0;while(cin>>s){vector<int>c;for(char x:s)c.push_back(x-'0');(minimal(c.data(),c.size())?ok:bad)++;}printf("direct check: minimal %d, not %d\n",ok,bad);return 0;}
 int N=atoi(av[1]),S0=3*(3*N/2-3)+1; // enumerate all hands, digits 0..8, with >= S0 tiles
 int c[16]={0};map<int,int>h; function<void(int,int)> go=[&](int k,int s){if(s+8*(N-k)<S0)return;if(k==N){if(s%3==1&&minimal(c,N))h[s]++;return;}for(c[k]=0;c[k]<9;c[k]++)go(k+1,s+c[k]);c[k]=0;};
 // note c[k] is reused by recursion only at deeper k
 go(0,0);printf("N=%d hands with >= %d tiles:",N,S0);for(auto&p:h)printf(" %d tiles:%d",p.first,p.second);puts("");}
