// Rebuilds the automaton for minimal full-sided hands with simplification (i) only, i.e. WITHOUT (ii) and (iii),
// and checks state by state that it accepts the same words as B (dfa.txt). Reads A from full8.txt.
#include <bits/stdc++.h>
using namespace std; const int C=9; typedef vector<unsigned short> V;
struct D{int n,st,dd;vector<array<int,C>> nx;vector<int> ac;};
static D load(const char*fn){ifstream f(fn);D d;f>>d.n>>d.st>>d.dd;d.nx.resize(d.n);d.ac.resize(d.n);
 for(int i=0;i<d.n;i++){f>>d.ac[i];for(int c=0;c<C;c++)f>>d.nx[i][c];} if(!f){puts("cannot read automaton");exit(1);} return d;}
int main(){
 D A=load("full8.txt"),B=load("dfa.txt"); int n=A.n;
 // sub[x*n+y]=1 claims L(x) subset L(y). Computed by backward search, then certified below by a forward-closed test.
 vector<char> sub(n*n,1); {vector<vector<pair<int,int>>> pre(n); for(int s=0;s<n;s++)for(int c=0;c<C;c++)pre[A.nx[s][c]].push_back({s,c});
  vector<int> qu; for(int x=0;x<n;x++)for(int y=0;y<n;y++)if(A.ac[x]&&!A.ac[y]){sub[x*n+y]=0;qu.push_back(x*n+y);}
  while(!qu.empty()){int z=qu.back();qu.pop_back();for(auto&f:pre[z/n])for(auto&g:pre[z%n])if(f.second==g.second){int w=f.first*n+g.first;if(sub[w]){sub[w]=0;qu.push_back(w);}}}}
 for(int x=0;x<n;x++)for(int y=0;y<n;y++)if(sub[x*n+y]){ bool ok=!A.ac[x]||A.ac[y]; for(int c=0;c<C;c++)ok&=sub[A.nx[x][c]*n+A.nx[y][c]]; if(!ok){puts("inclusion relation NOT certified");return 1;}}
 puts("inclusion relation certified");
 // a state is q followed by the sorted pairs e*4+phase; phase 1 complete, 2 two tiles missing, 3 one tile missing
 struct H{size_t operator()(const V&v)const{size_t h=1469598103934665603ull;for(auto x:v){h^=x;h*=1099511628211ull;h^=h>>29;}return h;}};
 unordered_map<V,int,H> id; vector<const V*> q; vector<int> im; bool good=true;
 auto visit=[&](V v,int b){ sort(v.begin()+1,v.end());v.erase(unique(v.begin()+1,v.end()),v.end());
   bool dead=v[0]==A.dd; for(size_t j=1;j<v.size()&&!dead;j++)if(v[j]%4==1&&sub[v[0]*n+v[j]/4])dead=true;       // simplification (i)
   if(dead)v={(unsigned short)A.dd};
   auto r=id.emplace(move(v),(int)id.size()); if(r.second){q.push_back(&r.first->first);im.push_back(b);} else if(im[r.first->second]!=b)good=false;};
 visit({(unsigned short)A.st},B.st);
 for(size_t i=0;i<q.size()&&good;i++){ const V v=*q[i]; int b=im[i];
   bool acc=A.ac[v[0]]; for(size_t j=1;j<v.size();j++)if(v[j]%4==1&&A.ac[v[j]/4])acc=false; if(acc!=(bool)B.ac[b])good=false;
   for(int c=0;c<C;c++){V w{(unsigned short)A.nx[v[0]][c]}; auto put=[&](int s,int p){if(s!=A.dd)w.push_back(s*4+p);};
     if(c>=3)put(A.nx[v[0]][c-3],1); if(c>=1)put(A.nx[v[0]][c-1],2);
     for(size_t j=1;j<v.size();j++){int s=v[j]/4,p=v[j]%4; if(p==1)put(A.nx[s][c],1); else if(c>=1)put(A.nx[s][c-1],p==2?3:1);}
     visit(w,B.nx[b][c]);}}
 if(!good){puts("DIFFERENT from B");return 1;}
 printf("without (ii),(iii): %zu states and a dead state; maps onto B with equal acceptance: same language\n",q.size()-1); return 0;}
