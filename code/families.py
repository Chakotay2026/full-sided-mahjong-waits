# Theorem 3 and Table 1: the explicit families u x^k v, checked for every k.
from extremal import st,ac,nx,hands
EVEN=[('22','45','3642'),('225355','45','3642')]
V4=('5353553642','53453642','53543642','533642')
ODD=[('224','54',v) for v in V4]+[('22535','54',v) for v in V4]+\
    [(u,'54','53642') for u in ('225335','22543544','2254354535','2254535435','225453553544','22545355354535')]
rev=lambda F:(F[2][::-1],F[1][::-1],F[0][::-1])
def step(q,w):
    for ch in w: q=nx[q][int(ch)]
    return q
def always(F):                                   # run the loop until the states repeat; v must be accepted from all of them
    u,x,v=F; q=step(st,u); seen=[]
    while q not in seen: seen.append(q); q=step(q,x)
    return all(ac[step(s,v)] for s in seen)
def word(F,N):
    u,x,v=F; k=N-len(u)-len(v); assert k>=0 and k%2==0; return u+x*(k//2)+v
for name,Fs,N0,N1,tau in (('even',EVEN,14,62,-16),('odd',ODD,23,63,-19)):
    A=Fs+[rev(F) for F in Fs]
    assert all(always(F) for F in A)
    assert all(2*sum(map(int,u+v))-9*len(u+v)==tau and sum(map(int,x))==9 for u,x,v in A)     # weight tau for every k
    for N in range(N0,N1+1,2):
        W=[word(F,N) for F in A]; assert len(set(W))==len(A) and set(W)==set(hands(N)[1]),N
    # for N >= 40 the first 20 letters lie in u x x x ..., the last 20 in ... x x x v, so they do not depend on N
    assert all(len(u)<=20 and len(v)<=20 for u,x,v in A)
    ends={((u+x*10)[:20],(x*10+v)[-20:]) for u,x,v in A}; assert len(ends)==len(A)
    print(name,'families with reversals:',len(A),'; accepted with extremal weight for every k; equal to the full list for N =',N0,'..',N1,'; distinct for every N >= 40')
