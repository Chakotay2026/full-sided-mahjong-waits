# Is the automaton of the first program (min.pkl) the same as B of the second (../dfa.txt)? Both are minimal, so it is a renaming of states.
import pickle
T,A=pickle.load(open('min.pkl','rb'))
f=open('../dfa.txt'); n,st,dd=map(int,f.readline().split()); R=[list(map(int,l.split())) for l in f]
m={-1:dd,0:st}; todo=[0]; ok=True
while todo:
    q=todo.pop(); ok&=bool(A[q])==bool(R[m[q]][0])
    for c in range(9):
        t=T[q][c]; u=R[m[q]][1+c]
        if t not in m: m[t]=u; todo.append(t)
        ok&=m[t]==u
print('first and second automaton for minimal hands:','identical up to renaming' if ok and len(m)==n and len(set(m.values()))==n else 'DIFFERENT',len(m)-1,'states')
