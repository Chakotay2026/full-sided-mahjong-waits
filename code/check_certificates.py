# Verifies the certificates of Theorems 2, 3 and 4. It only checks inequalities, equalities of finite vectors and
# initial values; it does no search and shares no code with make_certificates.py.
from fractions import Fraction
from math import comb
import sys
def need(ok,msg):
    if not ok: print('CERTIFICATE FAILS:',msg); sys.exit(1)
def rows(fn): return [l.split() for l in open(fn) if not l.startswith('#')]
class Dfa:
    def __init__(s,fn):
        R=rows(fn); s.n,s.start,s.dead=map(int,R[0]); s.acc=[r[0]=='1' for r in R[1:]]; s.to=[list(map(int,r[1:])) for r in R[1:]]
        need(len(s.to)==s.n and not s.acc[s.dead] and set(s.to[s.dead])=={s.dead},'automaton file '+fn)
num=lambda x: None if x=='-' else int(x)
B=Dfa('dfa.txt')
moves=[(q,c,t) for q in range(B.n) if q!=B.dead for c,t in enumerate(B.to[q]) if t!=B.dead]
# ---- Theorem 2 ----
six={}; h={}
for q,a,x,y in rows('certificates/upper_bound.txt'): six[int(q)]=num(a); h[int(q),0]=num(x); h[int(q),1]=num(y)
need(set(six)==set(range(B.n))-{B.dead},'states listed')
layer={B.start:0}                                      # exact maxima at length 6, recomputed
for _ in range(6):
    new={}
    for q,c,t in moves:
        if q in layer and (t not in new or new[t]<layer[q]+2*c-9): new[t]=layer[q]+2*c-9
    layer=new
need(all(six[q]==layer.get(q) for q in six),'values at length 6')
need(all(h[q,0] is not None and h[q,0]>=x for q,x in layer.items()),'(P1)')
for q,c,t in moves:
    for r in (0,1):
        if h[q,r] is not None: need(h[t,1-r] is not None and h[t,1-r]>=h[q,r]+2*c-9,'(P2)')
top=[max(h[q,r] for q in six if B.acc[q] and h[q,r] is not None) for r in (0,1)]
need(top==[-16,-19],'maximum at accepting states')
print('Theorem 2: (P1),(P2) hold on',2*len(moves),'inequalities; maximum over accepting states',*top)
# ---- Theorem 3 ----
G={}
for q,x,y in rows('certificates/extremal_potential.txt'): G[int(q),0]=num(x); G[int(q),1]=num(y)
need(all(G[q,0] is not None and G[q,0]>=0 for q in six if B.acc[q]),'(G1)')
for q,c,t in moves:
    for r in (0,1):
        if G[t,1-r] is not None: need(G[q,r] is not None and G[q,r]>=2*c-9+G[t,1-r],'(G2)')
def alive(v,r,tau): return {q:x for q,x in v.items() if G[q,r] is not None and x[0]+G[q,r]>=tau}
def advance(v):
    best={}
    for q,(x,m) in v.items():
        for c,t in enumerate(B.to[q]):
            if t!=B.dead: best.setdefault(t,[]).append((x+2*c-9,m))
    return {t:(max(l)[0],sum(m for y,m in l if y==max(l)[0])) for t,l in best.items()}
R=rows('certificates/extremal_vectors.txt'); i=0
while i<len(R):
    par,tau,k0,size=map(int,R[i][1:]); V={int(a):(int(b),int(c)) for a,b,c in R[i+1:i+1+size]}; i+=1+size
    v=alive({B.start:(0,1)},par%2,tau)
    for k in range(1,k0+1): v=alive(advance(v),(par-k)%2,tau)
    need(v==V,'alive vector at k0')
    a=alive(advance(v),(par-k0-1)%2,tau); b=alive(advance(a),(par-k0)%2,tau)
    need(b==V,'alive vector repeats after two steps')
    last=V if (par-k0)%2==0 else a
    cnt=sum(m for q,(x,m) in last.items() if B.acc[q] and x==tau)
    print(f'Theorem 3, N = {par} mod 2: alive vector at k = {k0} ({len(V)} states) and at k = {k0+1} ({len(a)} states), repeats; number of extremal hands for N >= {k0+(par-k0)%2}: {cnt}')
# ---- Theorem 4 ----
F={('full',2):lambda n:48*n+4,('full',3):lambda n:144*n*n+48*n-20,('full',4):lambda n:288*n**3+216*n*n-116*n+26,
   ('minimal',2):lambda n:26,('minimal',3):lambda n:81,('minimal',4):lambda n:270,
   ('live',2):lambda n:3*n+2,('live',3):lambda n:Fraction(9*n*n+15*n-48,2),('live',4):lambda n:Fraction(9*n**3+27*n*n-172*n+124,2)}
FROM={'full':2,'minimal':2,'live':1}                   # the formula is claimed from n = s + FROM on
DEG={'full':1,'minimal':0,'live':1}
R=rows('certificates/counts.txt'); need(len(R)==18,'nine cases')
for head,ls in zip(R[::2],R[1::2]):
    _,name,fn,s,j,k0=head; s,j,k0=int(s),int(j),int(k0); A=Dfa(fn); T=3*s+1; l=[num(x) for x in ls]
    letters={'full':8+3*(s-1),'minimal':8,'live':3}[name]; need(len(l)==A.n and len(A.to[0])==letters+1,'alphabet')
    need(l[A.dead] is None,'dead state')
    for q in range(A.n):
        if A.acc[q]: need(l[q] is not None and l[q]<=0,'(L1)')
        for c,t in enumerate(A.to[q]):
            if l[t] is not None: need(l[q] is not None and l[q]<=l[t]+c-1,'(L2)')
    v={(A.start,0):1}; hist=[v]; value=[None]
    for k in range(1,3*(-(-k0//3)+j)+1):
        w={}
        for (q,x),m in v.items():
            for c,t in enumerate(A.to[q]):
                y=x+c-1
                if l[t] is not None and y+l[t]<=T: w[t,y]=w.get((t,y),0)+m
        v=w; hist.append(v); value.append(sum(m for (q,x),m in v.items() if A.acc[q] and x==T))
    d={}
    for i in range(j+1):
        for key,m in hist[k0+3*i].items(): d[key]=d.get(key,0)+(-1)**(j-i)*comb(j,i)*m
    need(not any(d.values()),'difference of order j vanishes'); need((s-1)*DEG[name]<j,'degree of the formula is less than j')
    n0=-(-k0//3); need(all(F[name,s](n)==value[3*n] for n in range(s+FROM[name],n0+j)),'formula at small n')
    need(F[name,s](s+FROM[name]-1)!=value[3*(s+FROM[name]-1)],'start of the range is sharp')
    print(f'Theorem 4, {name}, m = n+{s}: letters 0..{letters}, j = {j}, k0 = {k0}, vector size {len(hist[k0])}; formula holds exactly from n = {s+FROM[name]}; n=1..:',*[value[3*n] for n in range(1,n0+j)])
print('ALL CERTIFICATES HOLD')
