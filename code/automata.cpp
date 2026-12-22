// Independent recheck of Conjecture 6.9 (arXiv:2611.06944). Written from the definitions only.
// Full-sided DFA: no pruning at all. Minimal DFA: subsets pruned by exact language inclusion on the full DFA
// (non-inclusion found by backward BFS). Result is Moore-minimised, so its size is canonical.
#include <bits/stdc++.h>
using namespace std;
typedef vector<int> V;
const int C=9;                       // digits 0..8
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
  int fa=A.nx.size(); vector<char> bad(fa*fa,0), meet(fa*fa,0); // bad[x*fa+y]: L(x) not subset of L(y); meet: L(x)&L(y) nonempty
  {vector<vector<pair<int,int>>> pre(fa); for(int s=0;s<fa;s++)for(int c=0;c<C;c++)pre[A.nx[s][c]].push_back({s,c});
   for(int pass=0;pass<2;pass++){auto&T=pass?meet:bad; vector<int> qu; for(int x=0;x<fa;x++)for(int y=0;y<fa;y++)if(A.ac[x]&&(pass?A.ac[y]:!A.ac[y])){T[x*fa+y]=1;qu.push_back(x*fa+y);}
    while(!qu.empty()){int z=qu.back();qu.pop_back();for(auto&f:pre[z/fa])for(auto&g:pre[z%fa])if(f.second==g.second){int w=f.first*fa+g.first;if(!T[w]){T[w]=1;qu.push_back(w);}}}}}
  // minimal: q + set E of (state,phase); phase 0 none(q) 1 done, 2 run needs 2 more, 3 run needs 1 more
  D M; unordered_map<string,int> mid; vector<V> mq;
  auto key=[](const V&v){return string((const char*)v.data(),v.size()*sizeof(int));};
  auto mg=[&](V v){sort(v.begin()+1,v.end());v.erase(unique(v.begin()+1,v.end()),v.end()); if(v[0]!=dA){V w{v[0]};bool kill=false;
      for(size_t j=1;j<v.size()&&!kill;j++){int e=v[j]/4,p=v[j]%4; if(p==1){if(!bad[v[0]*fa+e]){kill=true;break;} if(!meet[v[0]*fa+e])continue;}
        bool dom=false; for(size_t l=1;l<v.size()&&!dom;l++)if(l!=j&&v[l]%4==p){dom=!bad[e*fa+v[l]/4];} // distinct states of a minimal DFA have distinct languages
        if(!dom)w.push_back(v[j]);}
      v=kill?V{dA}:w;} else v={dA};
    string k=key(v);auto it=mid.find(k);if(it!=mid.end())return it->second;int n=mid.size();mid[k]=n;mq.push_back(v);return n;};
  mg({A.st});
  for(size_t i=0;i<mq.size();i++){V v=mq[i];array<int,C> a;
    for(int c=0;c<C;c++){V w{A.nx[v[0]][c]}; auto put=[&](int s,int ph){if(s!=dA)w.push_back(s*4+ph);};
      if(c>=3)put(A.nx[v[0]][c-3],1); if(c>=1)put(A.nx[v[0]][c-1],2);
      for(size_t j=1;j<v.size();j++){int s=v[j]/4,p=v[j]%4; if(p==1)put(A.nx[s][c],1); else if(c>=1)put(A.nx[s][c-1],p==2?3:1);}
      a[c]=mg(w);}
    M.nx.push_back(a); bool ok=A.ac[v[0]]; for(size_t j=1;j<v.size();j++)if(v[j]%4==1&&A.ac[v[j]/4])ok=false; M.ac.push_back(ok);
    if(mq.size()>6000000){puts("blowup M");return 1;}}
  D R=reduce(M); int dR=deadOf(R); int n=R.nx.size();
  printf("minimal: raw %zu  minimised %d (dead %s)\n",M.nx.size(),n,dR>=0?"included":"none");
  ofstream o("dfa.txt"); o<<n<<" "<<R.st<<" "<<dR<<"\n"; for(int i=0;i<n;i++){o<<(int)R.ac[i];for(int c=0;c<C;c++)o<<" "<<R.nx[i][c];o<<"\n";}
  // max tiles and counts per N; bound floor(3N/2)-3
  const int NEG=-1e9; vector<int> b(n,NEG); vector<__int128> ct(n,0); b[R.st]=0; ct[R.st]=1;
  for(int N=1;N<=60;N++){vector<int> e(n,NEG);vector<__int128> cc(n,0);
    for(int s=0;s<n;s++)if(s!=dR)for(int c=0;c<C;c++){int t=R.nx[s][c]; if(b[s]>NEG)e[t]=max(e[t],b[s]+c); if(N<30)cc[t]+=ct[s];}
    b=e;ct=cc;int mx=NEG;__int128 tot=0;for(int s=0;s<n;s++)if(R.ac[s]){mx=max(mx,b[s]);tot+=ct[s];}
    if(N<=14||N%15==0)printf("N=%d count=%lld maxtiles=%d m=%d formula=%d%s\n",N,N<=14?(long long)tot:-1LL,mx,mx<0?-1:(mx-1)/3,3*N/2-3,N>=6&&(mx-1)/3!=3*N/2-3?"  *** MISMATCH":"");}
  // certificate for all N: no positive cycle for weight 2c-9 on (state,parity); max from N=6
  // Bellman-Ford longest path from exact N=6 values
  vector<int> h(2*n,NEG); {vector<int> x(n,NEG);x[R.st]=0;for(int N=0;N<6;N++){vector<int> e(n,NEG);for(int s=0;s<n;s++)if(x[s]>NEG)for(int c=0;c<C;c++){int t=R.nx[s][c];if(t!=dR)e[t]=max(e[t],x[s]+2*c-9);}x=e;}for(int s=0;s<n;s++)h[2*s]=x[s];}
  bool ch=true;int it=0; while(ch&&it<=2*n+2){ch=false;it++;for(int s=0;s<n;s++)for(int p=0;p<2;p++)if(h[2*s+p]>NEG)for(int c=0;c<C;c++){int t=R.nx[s][c];if(t==dR)continue;int&u=h[2*t+1-p];int w=h[2*s+p]+2*c-9;if(w>u){u=w;ch=true;}}}
  int m0=NEG,m1=NEG;for(int s=0;s<n;s++)if(R.ac[s]){m0=max(m0,h[2*s]);m1=max(m1,h[2*s+1]);}
  printf("potential: %s after %d rounds; accept max even %d odd %d (claim -16,-19)\n",ch?"DIVERGES":"fixed point",it,m0,m1);
}
