import pickle,sys
from collections import defaultdict
from full import build,minimize
def table(T,A,NM,cap=None):
    v={(0,0):1};out={}
    for N in range(1,NM+1):
        w=defaultdict(int)
        for (q,s),x in v.items():
            for c,t in enumerate(T[q]):
                if t>=0: w[t,s+c]+=x
        v=w; d=defaultdict(int)
        for (q,s),x in v.items():
            if A[q]: d[s//3]+=x
        out[N]=dict(sorted(d.items()))
    return out
if __name__=="__main__":
    f=lambda d:" ".join(f"{a}:{b}" for a,b in d.items())
    T9,A9=minimize(*build(9));T8,A8=minimize(*build(8));T3,A3=minimize(*build(3));Tm,Am=pickle.load(open("min.pkl","rb"))
    t9=table(T9,A9,3);t8=table(T8,A8,7);t3=table(T3,A3,9);tm=table(Tm,Am,30)
    for N in range(1,7): print(f"N={N}\n full",f((t9 if N<4 else t8)[N]),"\n live",f(t3[N]),"\n min ",f(tm[N]))
    print("minimal by N:")
    for N in range(7,31): print(N,"total",sum(tm[N].values()),f(tm[N]))
