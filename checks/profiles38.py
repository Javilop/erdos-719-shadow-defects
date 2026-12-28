"""Degree and endpoint profiles for the additional two defects.

Two implementations are compared, then tested against the stated table.
Use only tuples of single-digit degrees. A degree >= 7 already forces
at least 21 triples with two edges, exceeding the permitted cost 16.
"""
from itertools import combinations
from collections import Counter
import cuts as c

EXPECTED = {
    (8, 4, "111111112222", (('11', 2), ('12', 4), ('22', 2))),
    (9, 8, "001122222222", (('11', 1), ('22', 8))),
    (9, 9, "000222222222", (('22', 9),)),
    (9, 9, "001112222223", (('11', 1), ('13', 1), ('22', 5), ('23', 2))),
    (9, 9, "001112222223", (('12', 3), ('22', 3), ('23', 3))),
    (9, 9, "111111111333", (('11', 2), ('13', 5), ('33', 2))),
    (9, 9, "111111111333", (('13', 9),)),
    (10, 15, "000122222234", (('14', 1), ('22', 3), ('23', 3), ('24', 3))),
    (10, 15, "011111222225", (('12', 5), ('25', 5))),
    (10, 16, "000022223333", (('23', 8), ('33', 2))),
    (10, 16, "000112222334", (('13', 1), ('14', 1), ('22', 2), ('23', 2), ('24', 2), ('33', 1), ('34', 1))),
}


def enumerate_profiles():
    trees, pool, states = [], [None], [{((0,), 0, '', '')}]
    for n in range(1, 13):
        trees = c.trees(trees, n)
        E, guard, bias, field = c.prefilter(n)
        bound = c.limits(n)
        part = set()
        for tree in trees:
            start = bias + sum(field[e] for e in tree)
            for k in range(min(10, bound[0])-len(tree)+1):
                for add in combinations(set(E)-set(tree), k):
                    if (start + sum(field[e] for e in add)) & guard:
                        continue
                    G = tree + add
                    w = c.statistics(n, G)[0]
                    if w > 16:
                        continue
                    d = Counter(i for e in G for i in e)
                    if max(d.values(), default=0) >= 7:
                        raise ArithmeticError("Degree incompatible with local cost")
                    D = ''.join(sorted(str(d[i]) for i in range(n)))
                    L = ''.join(sorted(''.join(sorted(str(d[i]) for i in e)) for e in G))
                    part.add((c.profile(n, G), w, D, L))
        pool.append(part)
        full = set()
        for k in range(1, n+1):
            for P,w,D,L in pool[k]:
                for Q,v,E,M in states[n-k]:
                    if w+v > 16 or P[0]+Q[0] > 10:
                        continue
                    R = c.combine(P,Q)
                    if all(x<=y for x,y in zip(R,bound)):
                        full.add((R,w+v,''.join(sorted(D+E)),L+M))
        states.append(full)
    result = set()
    for P, w, D, L in full:
        if (P[0], w) in ((8, 4), (9, 8), (9, 9), (10, 15), (10, 16)):
            pairs = Counter(L[i:i+2] for i in range(0, len(L), 2))
            result.add((P[0], w, D, tuple(sorted(pairs.items()))))
    return result


def verify():
    from centred import profiles
    actual = enumerate_profiles()
    if profiles != actual or actual != EXPECTED:
        raise ArithmeticError("Degree/edge table mismatch")
    for f, x, cap, target in [(339, 52, 12, 194), (340, 53, 13, 542)]:
        lower = 135*39 - 4*468 - 10*x - 38*cap
        upper10 = (252*31 - 24*f)*39 + 108*f
        if not (10*lower - upper10 == target > 0):
            raise ArithmeticError("Conditioned block check")
    return actual


if __name__ == "__main__":
    for row in sorted(verify()):
        print(*row)
    print("Both profile tables agree. Two margins at d=39: 194 and 542.")
