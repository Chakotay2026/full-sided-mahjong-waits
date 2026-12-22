# DFA for minimal full-sided waits (letters 0..8), built on full.py
import numpy as np, sys, pickle, time
from full import build, minimize
L=8
T,A=minimize(*build(L)); n=len(T)
TT=np.array([[n if x<0 else x for x in r] for r in T]+[[n]*(L+1)]); AA=np.array(A+[False])
# notinc[p,q]: L(p) not subset L(q);  meet[p,q]: L(p)&L(q) nonempty
notinc=AA[:,None]&~AA[None,:]; meet=AA[:,None]&AA[None,:]
for M in (notinc,meet):
    while True:
        s=M.sum()
        for c in range(L+1): M|=M[np.ix_(TT[:,c],TT[:,c])]
        if M.sum()==s: break
inc=~notinc
incl=inc.tolist(); ml=meet.tolist(); TL=TT.tolist(); DEAD=n
def norm(q,e1,e2,E):
    # returns canonical state or None
    if q==DEAD: return None
    E={e for e in E if e!=DEAD and ml[q][e]}
    iq=incl[q]
    for e in E:
        if iq[e]: return None
    out=[]
    for e in E:
        if not any(f!=e and incl[e][f] for f in E): out.append(e)
    return (q,e1,e2,tuple(sorted(out)))
st=(0,DEAD,DEAD,()); ids={st:0}; order=[st]; tr=[]; i=0; t0=time.time()
while i<len(order):
    q,e1,e2,E=order[i]; row=[]
    for c in range(L+1):
        E2={TL[e][c] for e in E}
        if c>=3: E2.add(TL[q][c-3])
        if c>=1: E2.add(TL[e2][c-1])
        s=norm(TL[q][c], TL[q][c-1] if c else DEAD, TL[e1][c-1] if c else DEAD, E2)
        if s is None: row.append(-1); continue
        if s not in ids: ids[s]=len(order); order.append(s)
        row.append(ids[s])
    tr.append(row); i+=1
    if i%50000==0: print(i,len(order),time.time()-t0,flush=True)
    if len(order)>6e6: print("too many"); sys.exit()
acc=[bool(AA[s[0]]) and not any(AA[e] for e in s[3]) for s in order]
print("raw",len(tr))
# trim
rev=[[] for _ in tr]
for a,r in enumerate(tr):
    for b in r:
        if b>=0: rev[b].append(a)
co=set(i for i,a in enumerate(acc) if a); stack=list(co)
while stack:
    for a in rev[stack.pop()]:
        if a not in co: co.add(a); stack.append(a)
tr=[[b if b in co else -1 for b in r] if i in co else [-1]*(L+1) for i,r in enumerate(tr)]
T2,A2=minimize(tr,acc); print("min",len(T2),sum(A2))
pickle.dump((T2,A2),open("min.pkl","wb"))
