// independent brute force from the definitions; no shared code with the automaton
#include <cstdio>
#include <cstdlib>
#include <map>
#include <vector>
using namespace std;
int N,L;
// exhaustive meld search (no canonical form / greedy lemma used)
bool meld(int*c,int i){ while(i<N&&c[i]==0)i++; if(i==N)return true;
  if(c[i]>=3){c[i]-=3;bool r=meld(c,i);c[i]+=3;if(r)return true;}
  if(i+2<N&&c[i+1]&&c[i+2]){c[i]--;c[i+1]--;c[i+2]--;bool r=meld(c,i);c[i]++;c[i+1]++;c[i+2]++;if(r)return true;}
  return false;}
bool win(int*c){for(int j=0;j<N;j++)if(c[j]>=2){c[j]-=2;bool r=meld(c,0);c[j]+=2;if(r)return true;}return false;}
bool full(int*c){for(int i=0;i<N;i++){c[i]++;bool r=win(c);c[i]--;if(!r)return false;}return true;}
// minimal by the paper's definition: some nonzero meldable d with c-d full (recursive over all d)
bool redu(int*c,int from){ // subtract one meld with index>=from, test, recurse
  for(int k=from;k<2*N;k++){ if(k<N){if(c[k]<3)continue;c[k]-=3;}else{int a=k-N;if(a+2>=N||!c[a]||!c[a+1]||!c[a+2])continue;c[a]--;c[a+1]--;c[a+2]--;}
    bool r=full(c)||redu(c,k);
    if(k<N)c[k]+=3;else{int a=k-N;c[a]++;c[a+1]++;c[a+2]++;}
    if(r)return true;}
  return false;}
int main(int ac,char**av){N=atoi(av[1]);L=atoi(av[2]);int c[16]={0};map<int,long>F,M,V;
  while(1){int s=0,mx=0;for(int i=0;i<N;i++){s+=c[i];if(c[i]>mx)mx=c[i];}
    if(s%3==1&&full(c)){F[s/3]++;if(mx<=3)V[s/3]++;if(!redu(c,0))M[s/3]++;}
    int i=0;while(i<N&&c[i]==L)c[i++]=0;if(i==N)break;c[i]++;}
  printf("N=%d L=%d\n full",N,L);for(auto&p:F)printf(" %d:%ld",p.first,p.second);
  printf("\n live");for(auto&p:V)printf(" %d:%ld",p.first,p.second);
  printf("\n min ");for(auto&p:M)printf(" %d:%ld",p.first,p.second);puts("");}
