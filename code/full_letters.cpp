// Independent recheck of Conjecture 6.9 (arXiv:2611.06944). Written from the definitions only.
// Full-sided DFA: no pruning at all. Minimal DFA: subsets pruned by exact language inclusion on the full DFA
// (non-inclusion found by backward BFS). Result is Moore-minimised, so its size is canonical.
#include <bits/stdc++.h>
using namespace std;
typedef vector<int> V;
#ifndef DIG
#define DIG 9
#endif
const int C=DIG;
// ---- winning-hand NFA: (a,b,p) a=runs started at k-2, b=at k-1, p=pair used; bitmask of 18
static unsigned stepSet(unsigned S,int c){
  unsigned R=0;
  for(int s=0;s<18;s++) if(S>>s&1){int p=s/9,a=s%9/3,b=s%3;
    for(int d=0;d<3;d++)for(int t=0;t+p<2;t++){int r=c-a-b-d-2*t; if(r>=0&&r%3==0) R|=1u<<((p+t)*9+b*3+d);}}
  return R;}
const unsigned FIN=1u<<9;
// Moore minimisation; next[s][c], acc[s]; returns class map, class count
struct D{vector<array<int,C>> nx; vector<char> ac; int st=0;};
static D reduce(const D&d){
  int n=d.nx.size(); vector<int> cl(n); for(int i=0;i<n;i++)cl[i]=d.ac[i]; int k=0;
  for(;;){ map<array<int,C+1>,int> m; vector<int> nc(n);
    for(int i=0;i<n;i++){array<int,C+1> key; key[C]=cl[i]; for(int c=0;c<C;c++)key[c]=cl[d.nx[i][c]];
      nc[i]=m.emplace(key,(int)m.size()).first->second;}
    int kk=m.size(); cl=nc; if(kk==k)break; k=kk;}
  D r; r.nx.resize(k); r.ac.resize(k); r.st=cl[d.st];
  for(int i=0;i<n;i++){r.ac[cl[i]]=d.ac[i]; for(int c=0;c<C;c++)r.nx[cl[i]][c]=cl[d.nx[i][c]];}
  return r;}
static int deadOf(const D&d){for(size_t i=0;i<d.nx.size();i++){bool z=!d.ac[i];for(int c=0;c<C;c++)z&=d.nx[i][c]==(int)i;if(z)return i;}return -1;}
int main(){
  // full-sided: state = (S0; every S_i kept, only exact duplicates removed)
  D F; map<vector<unsigned>,int> id; vector<vector<unsigned>> q;
  auto get=[&](vector<unsigned> v){sort(v.begin()+1,v.end());v.erase(unique(v.begin()+1,v.end()),v.end());
    for(size_t i=1;i<v.size();i++)if(!v[i]){v={0u,0u};break;}
    auto it=id.find(v); if(it!=id.end())return it->second; int k=id.size(); id[v]=k;q.push_back(v);return k;};
  get({1u});
  for(size_t i=0;i<q.size();i++){auto v=q[i];array<int,C> a;
    for(int c=0;c<C;c++){ if(v.size()==2&&!v[1]){a[c]=i;continue;}
      vector<unsigned> w{stepSet(v[0],c)}; for(size_t j=1;j<v.size();j++)w.push_back(stepSet(v[j],c)); w.push_back(stepSet(v[0],c+1)); a[c]=get(w);}
    F.nx.push_back(a); bool ok=v.size()>1; for(size_t j=1;j<v.size();j++)ok&=(v[j]&FIN)!=0; F.ac.push_back(ok);
    if(q.size()>4000000){puts("blowup F");return 1;}}
  D A=reduce(F); int dA=deadOf(A); printf("full: raw %zu  minimal %zu (dead state %s)\n",F.nx.size(),A.nx.size(),dA>=0?"included":"none");
  {ofstream o(string("full")+to_string(C-1)+".txt"); int n=A.nx.size(); o<<n<<" "<<A.st<<" "<<dA<<"\n"; for(int i=0;i<n;i++){o<<(int)A.ac[i];for(int c=0;c<C;c++)o<<" "<<A.nx[i][c];o<<"\n";}}
}
