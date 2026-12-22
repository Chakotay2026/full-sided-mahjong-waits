# Remark 7: the words in certificates/forbidden.txt occur in no minimal full-sided hand, and any sequence avoiding them
# has long-run average at most 9/2 (no cycle of positive weight 2c-9 in the automaton that avoids them).
from extremal import n,dd,nx
F=open('certificates/forbidden.txt').read().split(); S=set(F)
for w in F:
    I=set(range(n))-{dd}
    for ch in w: I={nx[s][int(ch)] for s in I}-{dd}
    assert not I,w
nodes=sorted({w[:i] for w in F for i in range(len(w))},key=lambda x:(len(x),x)); ix={w:i for i,w in enumerate(nodes)}; E=[]
for u in nodes:
    for c in '012345678':
        w=u+c
        if any(w[i:] in S for i in range(len(w))): continue
        while w not in ix: w=w[1:]
        E.append((ix[u],ix[w],2*int(c)-9))
h=[0]*len(nodes)
for _ in range(len(nodes)+1):
    if all(h[b]>=h[a]+g for a,b,g in E): break
    for a,b,g in E: h[b]=max(h[b],h[a]+g)
assert all(h[b]>=h[a]+g for a,b,g in E)
print(len(F),'words, each occurs in no minimal full-sided hand; together they force average at most 9/2')
