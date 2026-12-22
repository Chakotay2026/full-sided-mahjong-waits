# Certificate: number (and shape) of extremal minimal full-sided hands, for ALL N of each parity.
# f_N(s) = max over length-N prefixes reaching s of sum(2c-9), with multiplicity. g(p,s) = sup over suffixes of
# parity p from s to acceptance (finite: no positive cycle). A state with f_N(s)+g(parity of rest, s) < target can never
# lie on an extremal word, and pruning is inherited, so the pruned vector evolves autonomously:
# if it repeats after 2 steps, it repeats for ever.
f=open('dfa.txt'); n,st,dd=map(int,f.readline().split()); R=[list(map(int,l.split())) for l in f]
ac=[r[0] for r in R]; nx=[r[1:] for r in R]; NEG=-10**9
g=[[0 if ac[s] else NEG for s in range(n)],[NEG]*n]
while True:
    ch=False
    for s in range(n):
        if s==dd: continue
        for c in range(9):
            t=nx[s][c]
            if t==dd: continue
            for p in (0,1):
                v=g[1-p][t]+2*c-9
                if g[1-p][t]>NEG and v>g[p][s]: g[p][s]=v; ch=True
    if not ch: break
for par,target in ((0,-16),(1,-19)):
    cur={st:(0,1)}; hist=[]
    for N in range(0,80):
        rest=(par-N)%2
        cur={s:v for s,v in cur.items() if g[rest][s]>NEG and v[0]+g[rest][s]>=target}
        hist.append(cur)
        if N>=4 and hist[N]==hist[N-2] and hist[N-1]==hist[N-3]:
            tot=sum(v[1] for s,v in cur.items() if ac[s] and v[0]==target) if rest==0 else None
            tot=tot if tot is not None else sum(v[1] for s,v in hist[N-1].items() if ac[s] and v[0]==target)
            print('parity',par,'pruned vector periodic from N0 =',N-3,'support',len(hist[N]),len(hist[N-1]),'count for all N>=N0 of this parity:',tot); break
        nw={}
        for s,(v,k) in cur.items():
            for c in range(9):
                t=nx[s][c]
                if t==dd: continue
                u=v+2*c-9
                if t not in nw or u>nw[t][0]: nw[t]=(u,k)
                elif u==nw[t][0]: nw[t]=(u,nw[t][1]+k)
        cur=nw
    else: print('parity',par,'NOT periodic')
