# All minimal full-sided hands with the largest number of tiles, for a given number N of ranks (from dfa.txt).
def load(fn='dfa.txt'):
    with open(fn) as f:
        n,st,dd=map(int,f.readline().split()); R=[list(map(int,l.split())) for l in f]
    return n,st,dd,[r[0] for r in R],[r[1:] for r in R]
n,st,dd,ac,nx=load()
def hands(N):
    # suffix maxima, then enumerate the paths that attain them
    suf=[[0 if ac[s] else None for s in range(n)]]
    for _ in range(N):
        p=suf[-1]; suf.append([max((c+p[nx[s][c]] for c in range(9) if nx[s][c]!=dd and p[nx[s][c]] is not None),default=None) if s!=dd else None for s in range(n)])
    cur=[('',st)]
    for k in range(N,0,-1):
        cur=[(w+str(c),nx[s][c]) for w,s in cur for c in range(9) if nx[s][c]!=dd and suf[k-1][nx[s][c]] is not None and c+suf[k-1][nx[s][c]]==suf[k][s]]
    return suf[N][st],[w for w,_ in cur]
if __name__=='__main__':
    for N in range(2,31):
        t,h=hands(N); assert set(w[::-1] for w in h)==set(h)
        print(N,'m',(t-1)//3,'count',len(h),h if len(h)<=12 else '')
    print('all 28 for N = 23:',*sorted(hands(23)[1]))
