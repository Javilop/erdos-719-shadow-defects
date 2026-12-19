"""Negative controls. No official files are modified."""
from arithmetic import design, local, moments, check, SEEDS, W, WEIGHTS
from arithmetic import PAIR_TOTAL, PAIR_HITS
from cuts import solve, verify, require


def replace(t, i):
    return t[:i] + (t[i]+1,) + t[i+1:]


def cases(data):
    trees, count, table = data
    yield 'enumeration count', verify, (trees, count-1, table)
    yield 'tree counts', verify, (trees[:-1], count, table)
    yield 'edge counts', verify, (trees, count, {k: v for k, v in table.items() if k != 8})
    for i, (w, degree) in sorted(table.items()):
        yield 'minimum W', verify, (trees, count, {**table, i: (w+1, degree)})
    yield 'maximum degree at eleven', verify, (trees, count, {**table, 11: (36, 8)})
    for i in range(len(SEEDS)):
        yield 'orbit count', design, (SEEDS[:i]+SEEDS[i+1:],)
    yield 'points', design, ([[0, 0, 2, 4]] + SEEDS[1:],)
    for i in range(5):
        yield 'weights', design, (SEEDS, replace(WEIGHTS, i))
    for i in range(3):
        yield 'hits', moments, (replace(PAIR_HITS, i),)
        yield 'pair counts', moments, (PAIR_HITS, replace(PAIR_TOTAL, i))
    yield 'lower bounds', local, (W[:9]+(7,)+W[10:],)
    yield 'upper bound', check, (moments(), 37)


def main():
    data = solve()
    verify(*data)
    design()
    local()
    require(tuple(data[2][i][0] for i in range(12)) == W[:12], 'arithmetic table')
    check(moments())
    count = 0
    for message, fun, args in cases(data):
        try:
            fun(*args)
        except ValueError as exc:
            if str(exc) != message:
                raise
            count += 1
        else:
            raise RuntimeError('accepted corruption at ' + message)
    print('Negative controls rejected as expected:', count)


if __name__ == '__main__':
    main()
