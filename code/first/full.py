# DFA for full-sided waits. state=(A0 bitset18, frozenset antichain of 18-bit sets)
import sys, functools
def idx(p,a,b): return p*9+a*3+b
def mk(x,a,b):
    s=(x-a-b)%3
    return (s,a) if x>=a+b+s else None
@functools.lru_cache(None)
def step(A,c,d):
    r=0
    for p in (0,1):
        for a in range(3):
            for b in range(3):
                if A>>idx(p,a,b)&1:
                    t=mk(c+d,a,b)
                    if t: r|=1<<idx(p,*t)
                    if p==0:
                        t=mk(c+d-2,a,b)
                        if t: r|=1<<idx(1,*t)
    return r
ACC=1<<idx(1,0,0)
def antichain(S):
    S=sorted(S,key=lambda x:bin(x).count('1')); out=[]
    for x in S:
        if not any(y&x==y for y in out): out.append(x)
    return frozenset(out)
def build(L):
    st=(1<<idx(0,0,0),frozenset()); ids={st:0}; order=[st]; tr=[]; i=0
    while i<len(order):
        A,C=order[i]; row=[]
        for c in range(L+1):
            C2=[step(B,c,0) for B in C]+[step(A,c,1)]
            if min(C2)==0: row.append(-1); continue
            s=(step(A,c,0),antichain(C2))
            if s not in ids: ids[s]=len(order); order.append(s)
            row.append(ids[s])
        tr.append(row); i+=1
    acc=[len(C)>0 and all(B&ACC for B in C) for A,C in order]
    return tr,acc
def minimize(tr,acc):
    n=len(tr);k=len(tr[0]); D=n
    T=[r[:] for r in tr]+[[-1]*k]
    T=[[D if x==-1 else x for x in r] for r in T]; ac=list(acc)+[False]
    cl=[int(a) for a in ac]; m=len(set(cl))
    while True:
        sig={}; new=[]
        for i in range(n+1):
            key=(cl[i],)+tuple(cl[x] for x in T[i])
            new.append(sig.setdefault(key,len(sig)))
        if len(sig)==m: break
        cl=new;m=len(sig)
    # renumber BFS from start, dead -> -1
    dead=cl[D]; rep={}
    for i in range(n+1): rep.setdefault(cl[i],i)
    num={cl[0]:0}; order=[cl[0]]; out=[]
    for c in order:
        row=[]
        for x in T[rep[c]]:
            y=cl[x]
            if y==dead: row.append(-1); continue
            if y not in num: num[y]=len(order); order.append(y)
            row.append(num[y])
        out.append(row)
    return out,[ac[rep[c]] for c in order]
if __name__=="__main__":
    L=int(sys.argv[1]); tr,acc=build(L); print("states",len(tr))
    T,A=minimize(tr,acc); print("min",len(T),"acc",sum(A))
    from collections import defaultdict
    vec={(0,0):1}
    for N in range(1,19):
        nv=defaultdict(int)
        for (q,s),w in vec.items():
            for c,t in enumerate(T[q]):
                if t>=0 and s+c<=3*(N//3+4)+1+12: nv[t,s+c]+=w
        vec=nv
        cnt=defaultdict(int)
        for (q,s),w in vec.items():
            if A[q]: cnt[(s-1)//3]+=w
        print(N,sorted(cnt.items())[:4])
