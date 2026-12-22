# Independent count of full-sided / live / minimal (n,n+s)-waits, with an all-n certificate.
# v_N[state, tiles-N] = number of words; states that cannot reach acceptance with tiles-N = 3s+1 are pruned.
# If the k-th difference (step 3) of the whole pruned vector vanishes at one N0 it vanishes for all N >= N0.
import sys
from fractions import Fraction
from math import comb
def load(fn):
    f=open(fn); n,st,dd=map(int,f.readline().split()); R=[list(map(int,l.split())) for l in f]
    return n,st,dd,[r[0] for r in R],[r[1:] for r in R]
def run(fn,s,NM):
    n,st,dd,ac,nx=load(fn); T=3*s+1; INF=10**9
    lo=[0 if ac[q] else INF for q in range(n)]           # min of sum(c-1) from q to acceptance
    while True:
        ch=False
        for q in range(n):
            if q==dd: continue
            for c,t in enumerate(nx[q]):
                if t!=dd and lo[t]+c-1<lo[q]: lo[q]=lo[t]+c-1; ch=True
        if not ch: break
    v={(st,0):1}; H=[v]; val=[None]
    for N in range(1,NM+1):
        w={}
        for (q,e),x in v.items():
            for c,t in enumerate(nx[q]):
                if t!=dd and e+c-1+lo[t]<=T: k=(t,e+c-1); w[k]=w.get(k,0)+x
        v=w; H.append(v); val.append(sum(x for (q,e),x in v.items() if ac[q] and e==T))
    for k in range(1,7):
        for N0 in range(1,NM-3*k):
            d={}
            for j in range(k+1):
                for key,x in H[N0+3*j].items(): d[key]=d.get(key,0)+(-1)**(k-j)*comb(k,j)*x
            if not any(d.values()): return val,k,N0
    return val,None,None
P={('live',2):lambda n:3*n+2,('live',3):lambda n:Fraction(9*n*n+15*n-48,2),('live',4):lambda n:Fraction(9*n**3+27*n*n-172*n+124,2),
   ('full',2):lambda n:48*n+4,('full',3):lambda n:144*n*n+48*n-20,('full',4):lambda n:288*n**3+216*n*n-116*n+26,
   ('min',2):lambda n:26,('min',3):lambda n:81,('min',4):lambda n:270}
F={2:'full11.txt',3:'full14.txt',4:'full17.txt'}
for name,s in P:
    val,k,N0=run({'live':'full3.txt','full':F[s],'min':'dfa.txt'}[name],s,48)
    seq=[val[3*n] for n in range(1,17)]
    ok=[n for n in range(1,17) if P[name,s](n)!=seq[n-1]]
    # polynomial of degree<k matches at k consecutive n with 3n>=N0  => all n
    n1=max(ok,default=0)+1
    print(name,'s',s,seq[:7],'cert k',k,'N0',N0,'formula holds from n =',n1,'proved' if k and all(P[name,s](n)==seq[n-1] for n in range(-(-N0//3),-(-N0//3)+k)) else 'NOT PROVED',flush=True)
