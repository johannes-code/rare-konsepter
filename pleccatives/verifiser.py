"""Sjekker tallene i pleccative-posten.

- Tautrekking-addisjon: hvor mange av alle summer av tre tall (størrelse <= 5) avhenger av parentesene?
- Fortegnstabeller der minus ganger minus er pluss: hvilke er assosiative og distributive?

Kjør: python3 verifiser.py
"""
import itertools
S=[0,1,2] # +,-,|
nums=[(0,0)]+[(s,n) for s in S for n in range(1,6)]
def add(a,b):
    (sa,na),(sb,nb)=a,b
    if na==0: return b
    if nb==0: return a
    if sa==sb: return (sa,na+nb)
    if na==nb: return (0,0)
    return (sa,na-nb) if na>nb else (sb,nb-na)
def norm(x): return (0,0) if x[1]==0 else x
bad=sum(1 for a,b,c in itertools.product(nums,repeat=3) if norm(add(add(a,b),c))!=norm(add(a,add(b,c))))
print(len(nums)**3,bad,bad/len(nums)**3)
# sign tables: + identity, commutative, (-)(-)=+
small=[(0,0)]+[(s,n) for s in S for n in range(1,5)]
res=[]
for x,y in itertools.product(S,repeat=2):
    T={(0,0):0,(0,1):1,(1,0):1,(0,2):2,(2,0):2,(1,1):0,(1,2):x,(2,1):x,(2,2):y}
    assoc=all(T[T[a,b],c]==T[a,T[b,c]] for a,b,c in itertools.product(S,repeat=3))
    def mul(a,b):
        if a[1]==0 or b[1]==0: return (0,0)
        return (T[a[0],b[0]],a[1]*b[1])
    dist=all(norm(mul(a,add(b,c)))==norm(add(mul(a,b),mul(a,c))) for a,b,c in itertools.product(small,repeat=3))
    res.append((x,y,assoc,dist))
print(res)
