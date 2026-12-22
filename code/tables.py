# Numbers of full-sided, live and minimal hands by m for N <= 7 from the automata, printed in the format of first/brute.cpp.
import sys
from extremal import load
def table(fn,N,L):
    n,st,dd,ac,nx=load(fn); v={(st,0):1}
    for _ in range(N):
        w={}
        for (q,s),x in v.items():
            for c in range(min(L,len(nx[q])-1)+1):
                t=nx[q][c]
                if t!=dd: w[t,s+c]=w.get((t,s+c),0)+x
        v=w
    d={}
    for (q,s),x in v.items():
        if ac[q]: d[s//3]=d.get(s//3,0)+x
    return ' '.join(f'{m}:{d[m]}' for m in sorted(d))
for N,L in ((1,9),(2,9),(3,9),(4,8),(5,8),(6,8),(7,8)):
    print(f'N={N} L={L}\n full {table("full11.txt",N,L)}\n live {table("full3.txt",N,L)}\n min  {table("dfa.txt",N,L)}')
