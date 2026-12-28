"""Recompute the low profiles with centre-rooted trees and explicit cut enumeration."""
from itertools import combinations as choose
from math import comb as C
from collections import Counter

root={1:[()]}
def ht(T):return 1+max(map(ht,T),default=0)
def forests(order,m=1):
 if order==0:
    yield ()
 for i in range(m,order+1):
    for T in root[i]:
       for rest in forests(order-i,i):
          if rest and rest[0]<T and size(rest[0])==i:continue
          yield (T,)+rest
def size(T):return 1+sum(map(size,T))
def edges(T,i=0):
 point=i+1
 for b in T:
    yield i,point
    yield from edges(b,point)
    point+=size(b)
def free(n):
 if n==1:yield ()
 # unique centre or central edge, classified by rooted height
 for T in root[n]:
    if len(T)>1 and sorted(map(ht,T))[-1]==sorted(map(ht,T))[-2]:
       yield tuple(edges(T))
 for i in range(1,n//2+1):
    for U in root[i]:
       for V in root[n-i]:
          if i+i==n and U>V:continue
          if ht(U)==ht(V):
             yield tuple(edges(U))+((0,i),)+tuple(edges(V,i))
def cap(i):return C(i,2)+C(12-i,2)-23
def record(n,E):
 adj=[0]*n
 for i,j in E:
    adj[i]|=1<<j
    adj[j]|=1<<i
 d=[z.bit_count() for z in adj]
 w=sum(sum((adj[i]>>j)&1 for i,j in choose(S,2))>=2 for S in choose(range(n),3))
 if w>16:return
 score=[0]*(n+1)
 crossing=[0]*(1<<(n-1))
 for S in range(len(crossing)):
    if S:
       i=(S&-S).bit_length()-1
       crossing[S]=crossing[S^(1<<i)]+d[i]-2*(adj[i]&S).bit_count()
    k=S.bit_count()
    count=len(E)-crossing[S]
    if count>bounds[n][k]:return
    score[k]=score[n-k]=max(score[k],count)
 D=''.join(sorted(map(str,d)))
 Z=tuple(sorted(''.join(sorted([str(d[i]),str(d[j])])) for i,j in E))
 return (tuple(score),w,D,Z)
N=12
bounds={n:[min(cap(i+j) for j in range(13-n)) for i in range(n+1)] for n in range(1,13)}
expected=[0,1,1,1,2,3,6,11,23,47,106,235,551]
part={}
allstates={0:{((0,),0,'',())}}
for n in range(1,13):
 if n>1:root[n]=list(forests(n-1))
 trees=list(free(n))
 if len(trees)!=expected[n]: raise ArithmeticError('Free tree count')
 part[n]=set()
 for tree in trees:
    remaining=set(choose(range(n),2))-set(tree)
    for k in range(min(10,bounds[n][0])+2-n):
       for A in choose(remaining,k):
          result=record(n,tree+A)
          if result:part[n].add(result)
 full=allstates[n]=set()
 for i in range(1,n+1):
    for P,w,D,M in part[i]:
       for Q,v,E,L in allstates[n-i]:
          if P[0]+Q[0]>10 or w+v>16:continue
          score=[max(P[j]+Q[k-j] for j in range(max(0,k-n+i),min(i,k)+1)) for k in range(n+1)]
          if all(a<=b for a,b in zip(score,bounds[n])):
             full.add((tuple(score),w+v,''.join(sorted(D+E)),tuple(sorted(M+L))))

targets = ((8,4), (9,8), (9,9), (10,15), (10,16))
profiles = {(P[0], w, D, tuple(sorted(Counter(L).items())))
            for P,w,D,L in full if (P[0],w) in targets}
if __name__ == "__main__":
    for row in sorted(profiles):
        print(*row)
