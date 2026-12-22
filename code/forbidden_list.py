# Random search (400 runs, about 7 minutes) for a small set of words that occur in no minimal full-sided hand and force
# average <= 9/2. The best list found, 237 words, is certificates/forbidden.txt; check_forbidden.py verifies it.
# Set order of strings matters here, so a rerun can end with a slightly different list.
import random, itertools, collections, sys
f=open('dfa.txt'); n,st,dd=map(int,f.readline().split()); nx=[list(map(int,l.split()))[1:] for l in f]
live=[i for i in range(n) if i!=dd]
memo={'':frozenset(live)}
def img(w):
    if w not in memo: memo[w]=frozenset(nx[s][int(w[-1])] for s in img(w[:-1]))-{dd}
    return memo[w]
def forb(w): return not img(w)
def minforb(cyc):
    s=(cyc*8)[:len(cyc)+6]; r=set()
    for i in range(len(cyc)):
        for L in range(1,7):
            w=s[i:i+L]
            if len(w)==L and forb(w) and not forb(w[1:]) : r.add(w)
    return [w for w in r if not any(v!=w and v in w for v in r)]
def ac(F):
    nodes={''}
    for w in F:
        for i in range(len(w)): nodes.add(w[:i])
    nodes=sorted(nodes,key=lambda x:(len(x),x)); ix={w:i for i,w in enumerate(nodes)}; Fs=set(F); E=[]
    for u in nodes:
        for c in '012345678':
            w=u+c
            if any(w[i:] in Fs for i in range(len(w))): continue
            while w not in ix: w=w[1:]
            E.append((ix[u],ix[w],2*int(c)-9,c))
    return len(nodes),E
def poscycle(F):
    m,E=ac(F); h=[0]*m; pr=[None]*m
    for it in range(m+1):
        ch=False
        for a,b,g,c in E:
            if h[a]+g>h[b]: h[b]=h[a]+g; pr[b]=(a,c); ch=True
        if not ch: return None,max(h)
        # detect cycle in predecessor graph
        col=[0]*m
        for s in range(m):
            p=[];x=s
            while x is not None and col[x]==0: col[x]=s+1; p.append(x); x=pr[x][0] if pr[x] else None
            if x is not None and col[x]==s+1:
                w=[];y=x
                while True:
                    a,c=pr[y]; w.append(c); y=a
                    if y==x: break
                return ''.join(reversed(w)),None
    raise Exception
def solve(rng):
    F=[]
    while True:
        c,_=poscycle(F)
        if c is None: break
        k=minforb(c); assert k,c
        L=min(map(len,k)); F.append(rng.choice([w for w in k if len(w)==L]))
    F2=F[:]; rng.shuffle(F2); F2.sort(key=lambda w:-len(w))
    for w in F2:
        G=[v for v in F if v!=w]
        if poscycle(G)[0] is None: F=G
    return F
best=None
import time; t0=time.time(); seed=0
while seed<400:
    F=solve(random.Random(seed)); seed+=1
    k=(len(F),sum(map(len,F)))
    if best is None or k<best[0]: best=(k,sorted(F,key=lambda w:(len(w),w))); print(seed,k,best[1],poscycle(best[1]),flush=True)
print('runs',seed)
