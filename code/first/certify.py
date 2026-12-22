"""All-n certificates. (1) M(N) upper bound by potentials; (2) slice counts by vanishing differences of the state vector."""
import pickle, numpy as np
from fractions import Fraction as Fr
from full import build,minimize
Tm,Am=pickle.load(open("min.pkl","rb"))
def edges(T): return [(a,c,b) for a,r in enumerate(T) for c,b in enumerate(r) if b>=0]
# ---------- (1) max tiles. Work with weight 2*tiles-9*N on states x (N mod 2)
def maxcert(T,A,N0):
    E=edges(T); n=len(T); NEG=-10**9
    V=[NEG]*n;V[0]=0
    for N in range(N0):
        W=[NEG]*n
        for a,c,b in E:
            if V[a]>NEG and V[a]+c>W[b]: W[b]=V[a]+c
        V=W
    h={(q,N0%2):2*V[q]-9*N0 for q in range(n) if V[q]>NEG}
    # least fixpoint: h(b,1-r)>=h(a,r)+2c-9
    out={}
    for a,c,b in E: out.setdefault(a,[]).append((c,b))
    work=set(h); it=0
    while work:
        nw=set()
        for (a,r) in work:
            for c,b in out.get(a,[]):
                k=(b,1-r); val=h[a,r]+2*c-9
                if val>h.get(k,NEG): h[k]=val; nw.add(k)
        work=nw; it+=1
        assert it<5*n,"positive cycle: rate 9/2 is wrong"
    assert all(h[b,1-r]>=h[a,r]+2*c-9 for (a,r) in h for c,b in out.get(a,[]))
    return {r:max(h[q,r] for q in range(n) if A[q] and (q,r) in h) for r in (0,1)},it
print("upper bound on 2*tiles-9N for N>=6, by parity:",maxcert(Tm,Am,6))
# explicit lower-bound families, tested by the automaton for loops
def runT(T,q,w):
    for c in w: q=T[q][c] if q>=0 else -1
    return q
for name,pre,loop,post in (("u",[2,4,6,3],[5,4]*3,[2,2]),("v",[2,4,6,3,3,5,4],[5,4]*3,[2,2])):
    q=runT(Tm,0,pre);seen=[q]
    while True:
        q=runT(Tm,q,loop)
        if q in seen: break
        seen.append(q)
    print(name,"loop states",seen,"back to",q,"accept each",[Am[runT(Tm,s,post)] for s in seen])
# ---------- (2)
def slices(T,A,target,maxk=8,NM=260):
    """count words with tiles-N==target; returns values and (k,N0): D^k v_N0==0, D=shift by 3"""
    E=edges(T);n=len(T);INF=10**9
    al=[INF]*n;al[0]=0;be=[0 if A[q] else INF for q in range(n)]
    for D,f in ((al,1),(be,0)):
        ch=True;it=0
        while ch:
            ch=False;it+=1;assert it<n+5,"negative cycle"
            for a,c,b in E:
                x,y=(a,b) if f else (b,a)
                if D[x]+c-1<D[y]: D[y]=D[x]+c-1;ch=True
    ok=lambda q,e:e+be[q]<=target and be[q]<INF
    out={}
    for a,c,b in E: out.setdefault(a,[]).append((c-1,b))
    v={(0,0):1};H=[v];val=[None]
    for N in range(1,NM+1):
        w={}
        for (q,e),x in v.items():
            for d,b in out.get(q,[]):
                if ok(b,e+d): w[b,e+d]=w.get((b,e+d),0)+x
        v=w;H.append(v);val.append(sum(x for (q,e),x in v.items() if A[q] and e==target))
    def diff(N,k):
        r={}
        from math import comb
        for j in range(k+1):
            s=(-1)**(k-j)*comb(k,j)
            for key,x in H[N+3*j].items():
                r[key]=r.get(key,0)+s*x
        return not any(r.values())
    for k in range(1,maxk+1):
        if diff(NM-3*k,k):
            N0=next(N for N in range(1,NM) if diff(N,k)); break
    else: return val,None,len(H[-1])
    return val,(k,N0),len(H[-1])
def poly(val,r,k,N0):
    """exact polynomial in n for N=3n+r, by Newton/Lagrange, and first n from which it holds"""
    n0=(N0-r+2)//3; xs=[n0+i for i in range(k)]; ys=[val[3*x+r] for x in xs]
    co=[Fr(0)]*k
    for i in range(k):
        p=[Fr(ys[i])]
        for j in range(k):
            if j!=i:
                p=[(p[t-1] if t else 0)-xs[j]*(p[t] if t<len(p) else 0) for t in range(len(p)+1)]
                p=[x/Fr(xs[i]-xs[j]) for x in p]
        co=[a+b for a,b in zip(co,p)]
    ev=lambda x:sum(c*x**t for t,c in enumerate(co))
    n1=n0
    while n1-1>=0 and 3*(n1-1)+r>=1 and ev(n1-1)==val[3*(n1-1)+r]: n1-=1
    return "+".join(f"({c})n^{t}" for t,c in enumerate(co) if c) or "0",n1,[val[3*x+r] for x in range(0,n1+4) if 3*x+r>0]
T3,A3=minimize(*build(3))
def report(name,T,A,s,rs=(0,)):
    for r in rs:
        # N=3n+r, m=n+s : tiles-N = 3s+1-r
        val,cert,sz=slices(T,A,3*s+1-r)
        print(name,f"N=3n+{r}, m=n+{s}: cert D^k v=0 at (k,N0)={cert}, support {sz};",poly(val,r,*cert) if cert else val[r+3:40:3],flush=True)
for s in range(1,6): report("live",T3,A3,s)
for s in range(1,5): 
    T,A=minimize(*build(8+3*(s-1))); report("full",T,A,s)
for s in range(1,7): report("minimal",Tm,Am,s)
