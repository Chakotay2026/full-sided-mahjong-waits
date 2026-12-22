# States of the automaton after 2463(54)^j and 24633(54)^j, and acceptance after 22.
f=open('dfa.txt'); n,st,dd=map(int,f.readline().split()); R=[list(map(int,l.split())) for l in f]
def step(q,w):
    for ch in w: q=R[q][1+int(ch)]
    return q
for pre in ('2463','24633'):
    q=step(st,pre); seen=[]
    while q not in seen: seen.append(q); q=step(q,'54')
    print(pre,'states',len(seen),'last one fixed by 54:',q==seen[-1],'accepted after 22:',all(R[step(s,'22')][0] for s in seen))
