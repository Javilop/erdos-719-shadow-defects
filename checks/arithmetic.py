"""Exact finite arithmetic for the 13-point shadow theorem."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations as choose
from math import comb as C
from cuts import require, cap

SEEDS = [[0,1,2,4],
         [0,1,5,7],
         [0,6,7,8],
         [4,5,7,8],
         [2,3,7,8],
         [7,9,10,11],
         [1,7,8,10],
         [3,5,7,9],
         [2,5,7,10],
         [2,4,7,9],
         [1,6,7,9],
         [3,6,7,10],
         [0,4,7,10]]
W = (0, 0, 0, 0, 0, 0, 0, 1, 4, 8, 15, 36, 36, 36)
WEIGHTS = (24, 21, 28, 0, 252)
PAIR_HITS = (2676, 2886, 654)
PAIR_TOTAL = (17160, 19305, 4290)


def design(seeds=SEEDS, expected=WEIGHTS):
    def translate(base, j):
        require(len(set(base)) == 4 and all(0 <= i < 14 for i in base), 'points')
        return frozenset(i//7 * 7 + (i+j) % 7 for i in base)
    blocks = {translate(base, j) for base in seeds for j in range(7)}
    require(len(blocks) == 91, 'orbit count')
    triples = {frozenset(t) for b in blocks for t in choose(b, 3)}
    require(len(triples) == 4*len(blocks) == C(14, 3), 'Steiner property')
    require(11*len(blocks) == C(14, 4), 'hit rate')
    require(len(expected) == 5, 'weight count')
    for b in blocks:
        counts = Counter(len(b & x) for x in blocks)
        require(tuple(counts[i] for i in range(5)) == (20, 40, 30, 0, 1), 'distances')
        for i, w in enumerate(expected):
            require(w*C(4, i)*C(10, 4-i) == 252*counts[i], 'weights')
            require((w - 24 + 3*i) % 5 == 0, 'linear congruence')


def cyclic(sizes):
    colours = [i for i, s in enumerate(sizes) for _ in range(s)]

    def bought(t):
        c = [sum(colours[x] == i for x in t) for i in range(3)]
        return 3 in c or any(c[i] == 2 and c[(i-1) % 3] == 1 for i in range(3))

    v = range(len(colours))
    triples = [frozenset(t) for t in choose(v, 3)]
    cover = {t for t in triples if bought(t)}
    require(all(any(frozenset(t) in cover for t in choose(b, 3))
                for b in choose(v, 4)), 'cyclic cover')
    return triples, cover


def moments(hits=PAIR_HITS, total=PAIR_TOTAL):
    def types(triples):
        c = Counter(len(a & b) for a, b in choose(triples, 2))
        return tuple(c[i] for i in range(3))

    require(len(cyclic([4, 4, 4])[1]) == 84, '12-point cost')
    triples, cover = cyclic([5, 4, 4])
    require(len(cover) == 112, '13-point cost')
    require(types(cover) == hits, 'hits')
    require(types(triples) == total, 'pair counts')
    prob = [Q(x, y) for x, y in zip(hits, total)]
    p, q, r = prob
    require(q < p and p - 2*q + r > 0, 'moment signs')
    return prob


def local(w=W):
    require(len(w) == 14 and all(w[i] <= w[11] for i in [12, 13]), 'monotonicity')
    require(C(12, 2)*cap(6)//(2*C(6, 2)) == 15 < 2*9-1, 'unique centre')
    require(11 + (11-9) == 13, 'star size')
    for t, z in enumerate(w):
        a = z - 4*t + 28
        require(a >= 0 and z >= 7*t - 55, 'lower bounds')
        require(t >= 6 or a > 4, 'six')
        require(t < 6 or C(t, 2) <= 8*t - 36 + a, 'second moment')
    for i in range(5):
        h = sum(sum(x != j for j in range(i)) >= 2 for x in range(4))
        require(h == [0, 0, 2, 4, 4][i], 'incidences')
        require(2 - 2*i + h <= 2*(i == 0), 'shadow count')


def maximum_rows(m):
    return 11*m - int(m % 5 != 0)


def check(prob, losses=36):
    require(3*((C(12, 4)-9*8-losses+10)//11) >= 84, 'twelve')
    require(13*13//3 == 56, 'range')
    exceptional = []
    margins = []
    p, q, r = prob
    for d in range(57):
        twice = 2*(715-10*d)
        twice += max(0, 4*3*d-28*13, 7*3*d-55*13)
        full = (twice+1)//2
        require(full == max(715-10*d, 533-4*d, (716+d)//2), 'envelope')
        m = next(j for j in range(66) if maximum_rows(j) >= full-losses)
        bound = 112*(286-d)//286
        if 3*m >= bound:
            continue
        exceptional.append(d)
        require(m == 32 and d in (37, 38), 'exception')
        require(maximum_rows(32)+losses <= 387, 'upper bound')
        ell = 6*3*d
        if d == 37:
            slack = 2*(387-715+10*d) - 4*(3*d) + 28*13
            require(slack == 4, 'slack')
            ell = 8*3*d-36*13+slack
            require(ell == 424, 'moment upper bound')
        second = 2*(p*C(d, 2) + (q-p)*ell + (p-2*q+r)*(3*d-78))
        margins.append(second - 14*Q(112*d, 286))
        require(margins[-1] > 0 and 112-16 <= 3*m, 'moment test')
    require(exceptional == [37, 38], 'exceptions')
    return margins


if __name__ == '__main__':
    design()
    local()
    print('91 design blocks, 364 triples, all 91 conditional distributions checked.')
    print('Shadow estimates checked for degrees 0 to 13.')
    print('57 cases including 37 and 38. Exact moment margins:', *check(moments()))
    from profiles38 import verify as check_profiles
    check_profiles()
