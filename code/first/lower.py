"""Lower bound for every N>=6: words (2,4,6,3)(5,4)^j(2,2) and (2,4,6,3,3)(5,4)^j(2,2), any j>=0, are minimal full-sided."""
import pickle
T,A=pickle.load(open("min.pkl","rb"))
def run(q,w):
    for c in w: q=T[q][c] if q>=0 else -1
    return q
for pre in ([2,4,6,3],[2,4,6,3,3]):
    q=run(0,pre); seen=[]
    while q not in seen: seen.append(q); q=run(q,[5,4])
    print("prefix",pre,"states",seen,"returns to",q,"accepted after (2,2):",[A[run(s,[2,2])] for s in seen])
    for j in range(4):
        w=pre+[5,4]*j+[2,2]; N=len(w); assert (sum(w)-1)//3==3*N//2-3 and sum(w)%3==1
