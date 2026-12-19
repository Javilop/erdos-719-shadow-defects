"""Extrema of sparse graphs under the cut inequalities in Section 3.

No graph files or third-party packages are used.  A state is a pair
(order, cut profile).  The profile records the largest possible number
of internal edges for each size of the first side.  Entry 0 is the
number of edges.  For each state store two separate lower bounds,
on the number of triples with at least two edges and on maximum degree.
"""
from functools import lru_cache
from itertools import combinations
from math import comb

N = 12
LIMIT = 11


def require(condition, label):
    if not condition:
        raise ValueError(label)


def cap(side):
    return comb(side, 2) + comb(N-side, 2) - 23


@lru_cache(None)
def limits(n):
    return tuple(min(cap(i+j) for j in range(N-n+1)) for i in range(n+1))


def code(n, edges):
    """Equal strings give isomorphic trees by matching the subtrees."""
    adjacency = [[] for _ in range(n)]
    for x, y in edges:
        adjacency[x].append(y)
        adjacency[y].append(x)

    def rooted(x, parent):
        children = [rooted(y, x) for y in adjacency[x] if y != parent]
        return '(' + ''.join(sorted(children)) + ')'

    return min(rooted(x, -1) for x in range(n))


def trees(previous, n):
    if n == 1:
        return [()]
    result = {}
    for forest in previous:
        for u in range(n-1):
            t = forest + ((u, n-1),)
            result[code(n, t)] = t
    return list(result.values())


def prefilter(n):
    """One five-bit field per cut. Field values stay below 16 + 11."""
    possible = tuple(combinations(range(n), 2))
    bounds = limits(n)
    # It suffices to consider the side omitting the last vertex.
    indices = range(1 << (n-1))
    guard = sum(16 << (5*i) for i in indices)
    offset = sum((15 - min(15, bounds[i.bit_count()])) << (5*i) for i in indices)
    fields = {(x, y): sum(1 << (5*i) for i in indices
                          if ((i >> x) & 1) == ((i >> y) & 1))
              for x, y in possible}
    return possible, guard, offset, fields


def profile(n, graph):
    """Direct count on every bipartition of a surviving component."""
    scores = [0] * (n+1)
    for bits in range(1 << (n-1)):
        k = bits.bit_count()
        value = sum(((bits >> x) & 1) == ((bits >> y) & 1) for x, y in graph)
        scores[k] = scores[n-k] = max(scores[k], value)
    return tuple(scores)


def statistics(n, edges):
    adj = [0] * n
    for x, y in edges:
        adj[x] |= 1 << y
        adj[y] |= 1 << x
    # In a triple with three edges each wedge is counted once per centre.
    degrees = [x.bit_count() for x in adj]
    wedges = sum(comb(d, 2) for d in degrees)
    three = sum((adj[x] & adj[y]).bit_count() for x, y in edges)
    require(three % 3 == 0, 'triangle count')
    return wedges - 2 * (three // 3), max(degrees)


def keep(table, key, w, degree):
    if key in table:
        p, q = table[key]
        table[key] = (min(w, p), min(degree, q))
    else:
        table[key] = (w, degree)


def connected(n, reps):
    possible, guard, offset, fields = prefilter(n)
    good = {}
    count = 0
    bounds = limits(n)
    for t in reps:
        fixed = offset + sum(fields[e] for e in t)
        available = [e for e in possible if e not in t]
        for k in range(min(LIMIT, bounds[0])-len(t)+1):
            for extra in combinations(available, k):
                count += 1
                if (fixed + sum(fields[e] for e in extra)) & guard:
                    continue
                edges = t + extra
                key = profile(n, edges)
                require(all(s <= b for s, b in zip(key, bounds)), 'cut filter')
                keep(good, key, *statistics(n, edges))
    return good, count


def combine(g, h):
    # g and h include entry 0.
    total = [0] * (len(g) + len(h) - 1)
    for i, x in enumerate(g):
        for j, y in enumerate(h):
            total[i+j] = max(total[i+j], x+y)
    return tuple(total)


def solve():
    reps = []
    sizes = []
    components = {}
    states = {0: {(0,): (0, 0)}}
    generated = 0
    for n in range(1, N+1):
        reps = trees(reps, n)
        sizes.append(len(reps))
        components[n], count = connected(n, reps)
        generated += count
        full = {}
        for m in range(1, n+1):
            for g, (p, q) in components[m].items():
                for h, (u, v) in states[n-m].items():
                    if g[0] + h[0] > LIMIT:
                        continue
                    key = combine(g, h)
                    if all(s <= b for s, b in zip(key, limits(n))):
                        keep(full, key, p+u, max(q, v))
        states[n] = full
    result = {}
    for g, (p, q) in states[N].items():
        keep(result, g[0], p, q)
    return sizes, generated, result


def verify(sizes, generated, result):
    require(sizes == [1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551], 'tree counts')
    require(generated == 430558, 'enumeration count')
    require(set(result) == set(range(12)), 'edge counts')
    require([result[i][0] for i in range(12)] ==
            [0, 0, 0, 0, 0, 0, 0, 1, 4, 8, 15, 36], 'minimum W')
    require(result[11][1] == 9, 'maximum degree at eleven')


if __name__ == '__main__':
    data = solve()
    verify(*data)
    print('Tree counts:', *data[0])
    print('Spanning trees with extra edges, including repetitions:', data[1])
    print('Minimum W:', *(data[2][i][0] for i in range(12)))
    print('Minimum maximum degree at eleven edges:', data[2][11][1])
