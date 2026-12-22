# Writes the certificates in certificates/ (search side). check_certificates.py verifies them without repeating the search.
# State numbers refer to dfa.txt (automaton B) and full*.txt (automaton A for a given number of letters).
import os
from math import comb
os.makedirs('certificates',exist_ok=True)
def load(fn):
    with open(fn) as f:
        n,st,dd=map(int,f.readline().split()); R=[list(map(int,l.split())) for l in f]
    return n,st,dd,[r[0] for r in R],[r[1:] for r in R]
n,st,dd,ac,nx=load('dfa.txt')
E=[(q,c,t) for q in range(n) if q!=dd for c,t in enumerate(nx[q]) if t!=dd]
# --- Theorem 2: h(q,r), least solution of the inequalities (P1),(P2)
f={st:0}
for _ in range(6):
    g={}
    for q,c,t in E:
        if q in f: g[t]=max(g.get(t,-10**9),f[q]+2*c-9)
    f=g
h={(q,0):x for q,x in f.items()}
ch=True
while ch:
    ch=False
    for q,c,t in E:
        for r in (0,1):
            if (q,r) in h and h[q,r]+2*c-9>h.get((t,1-r),-10**9): h[t,1-r]=h[q,r]+2*c-9; ch=True
with open('certificates/upper_bound.txt','w') as o:
    o.write('# state  largest weight of a word of length 6 (or -)  h(q,0)  h(q,1)\n')
    for q in range(n):
        if q!=dd: o.write(f"{q} {f.get(q,'-')} {h.get((q,0),'-')} {h.get((q,1),'-')}\n")
# --- Theorem 3: G(q,r) and the two repeating vectors
G={(q,0):0 for q in range(n) if ac[q]}
ch=True
while ch:
    ch=False
    for q,c,t in E:
        for r in (0,1):
            if (t,1-r) in G and G[t,1-r]+2*c-9>G.get((q,r),-10**9): G[q,r]=G[t,1-r]+2*c-9; ch=True
with open('certificates/extremal_potential.txt','w') as o:
    o.write('# state  G(q,0)  G(q,1)\n')
    for q in range(n):
        if q!=dd: o.write(f"{q} {G.get((q,0),'-')} {G.get((q,1),'-')}\n")
def run(par,tau,K):
    v={st:(0,1)}; H=[]
    for k in range(K+1):
        r=(par-k)%2; v={q:x for q,x in v.items() if (q,r) in G and x[0]+G[q,r]>=tau}; H.append(v); w={}
        for q,(x,m) in v.items():
            for c,t in enumerate(nx[q]):
                if t==dd: continue
                y=x+2*c-9
                if t not in w or y>w[t][0]: w[t]=(y,m)
                elif y==w[t][0]: w[t]=(y,w[t][1]+m)
        v=w
    return H
with open('certificates/extremal_vectors.txt','w') as o:
    o.write('# parity tau k0, then the alive vector at k0 (equal to the one at k0+2): state  f  mu\n')
    for par,tau in ((0,-16),(1,-19)):
        H=run(par,tau,60); k0=next(k for k in range(58) if H[k]==H[k+2])
        o.write(f'parity {par} {tau} {k0} {len(H[k0])}\n')
        for q in sorted(H[k0]): o.write(f'{q} {H[k0][q][0]} {H[k0][q][1]}\n')
# --- Theorem 4: lower bounds l(q) and (j,k0)
with open('certificates/counts.txt','w') as o:
    o.write('# case file s j k0; then l(q) for every state (- if acceptance cannot be reached)\n')
    for name in ('full','minimal','live'):
        for s in (2,3,4):
            fn={'full':{2:'full11.txt',3:'full14.txt',4:'full17.txt'}[s],'minimal':'dfa.txt','live':'full3.txt'}[name]
            n1,st1,dd1,ac1,nx1=load(fn); T=3*s+1; INF=10**9
            l=[0 if a else INF for a in ac1]; ch=True
            while ch:
                ch=False
                for q in range(n1):
                    for c,t in enumerate(nx1[q]):
                        if t!=dd1 and l[t]<INF and l[t]+c-1<l[q]: l[q]=l[t]+c-1; ch=True
            v={(st1,0):1}; H=[v]
            for k in range(45):
                w={}
                for (q,x),m in v.items():
                    for c,t in enumerate(nx1[q]):
                        if x+c-1+l[t]<=T: w[t,x+c-1]=w.get((t,x+c-1),0)+m
                v=w; H.append(v)
            def zero(j,k):
                d={}
                for i in range(j+1):
                    for key,m in H[k+3*i].items(): d[key]=d.get(key,0)+(-1)**(j-i)*comb(j,i)*m
                return not any(d.values())
            j,k0=next((j,k) for j in range(1,6) for k in range(1,28) if zero(j,k))
            o.write(f'case {name} {fn} {s} {j} {k0}\n'+' '.join('-' if x==INF else str(x) for x in l)+'\n')
