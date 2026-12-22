import pickle,random,subprocess
from full import build,minimize
random.seed(20261222)
Tm,Am=pickle.load(open("min.pkl","rb"));T,A=minimize(*build(9))
def ways(T,A,NM):
    B=[[1 if a else 0 for a in A]]
    for _ in range(NM): B.append([sum(B[-1][b] for b in r if b>=0) for r in T])
    return B
Bm=ways(Tm,Am,18);Bf=ways(T,A,18)
def samp(T,B,N):
    q=0;w=[]
    for i in range(N):
        W=[B[N-1-i][b] if b>=0 else 0 for b in T[q]];c=random.choices(range(len(W)),W)[0];w.append(c);q=T[q][c]
    return w
def acc(T,A,w):
    q=0
    for c in w:
        if c>=len(T[0]): return None
        q=T[q][c]
        if q<0: return False
    return A[q]
L=[]
for _ in range(6000):
    N=random.randint(7,18);u=samp(Tm,Bm,N) if random.random()<.6 else samp(T,Bf,N)
    L.append(u); v=u[:]
    for _ in range(random.randint(1,2)):   # size-preserving move, or add a meld
        i,j=random.randrange(N),random.randrange(N)
        if v[i]: v[i]-=1;v[j]+=1
    L.append(v)
    z=u[:];k=random.randrange(N-2)
    if random.random()<.5: z[k]+=3
    else:
        for t in range(3): z[k+t]+=1
    L.append(z)
L=[w for w in L if max(w)<=9]
out=subprocess.run(["./check1"],input="\n".join(f"{len(w)} "+" ".join(map(str,w)) for w in L),capture_output=True,text=True).stdout.split("\n")
bad=0;st={}
for w,o in zip(L,out):
    f,m=map(int,o.split());af=acc(T,A,w);am=bool(acc(Tm,Am,w))
    if max(w)>8: am=False
    st[f,m]=st.get((f,m),0)+1
    if bool(af)!=bool(f) or am!=bool(m): bad+=1
print("tested",len(L),"by (full,minimal):",st,"mismatches",bad)
