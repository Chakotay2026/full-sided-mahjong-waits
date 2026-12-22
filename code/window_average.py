# rho_L: largest average letter of a periodic sequence whose length-L windows all occur in minimal full-sided hands.
from fractions import Fraction
f=open('dfa.txt'); n,st,dd=map(int,f.readline().split()); nx=[list(map(int,l.split()))[1:] for l in f]
img={'':frozenset(i for i in range(n) if i!=dd)}; lev=['']
for L in range(1,7):
    new=[]
    for w in lev:
        for c in range(9):
            t=frozenset(nx[s][c] for s in img[w])-{dd}
            if t: img[w+str(c)]=t; new.append(w+str(c))
    lev=new
    if L<2: continue
    lam=Fraction(0); cyc=None
    while True:
        h={}; pr={}
        for w in lev: h[w[:-1]]=h[w[1:]]=0
        E=[(w[:-1],w[1:],int(w[-1])*lam.denominator-lam.numerator) for w in lev]; found=None
        for it in range(len(h)+1):
            ch=False
            for a,b,g in E:
                if h[a]+g>h[b]: h[b]=h[a]+g; pr[b]=a; ch=True
            if not ch: break
            col={}
            for s in h:
                x=s
                while x is not None and x not in col: col[x]=s; x=pr.get(x)
                if x is not None and col[x]==s:
                    c=[]; y=x
                    while True:
                        c.append(y[-1]); y=pr[y]
                        if y==x: break
                    found=''.join(reversed(c)); break
            if found: break
        if not found: break          # no cycle above lam: lam is the maximum
        lam=Fraction(sum(map(int,found)),len(found)); cyc=found
    print('L',L,'rho',lam,'attained by',cyc,flush=True)
