"""Provided Lab 11 checks, including independent exhaustive small cases."""
from copy import deepcopy
from itertools import combinations


def check_dp(knapsack_table, knapsack_items, lcs_table, lcs_sequence):
    cases = []
    for weights, values, capacity, chosen in [
        ([6, 5, 5], [30, 20, 20], 10, [1, 2]),
        ([], [], 4, []), ([2], [7], 0, []), ([5], [9], 3, []),
        ([2], [3], 4, [0]), ([1, 1], [5, 5], 1, [0]),
        ([1, 2], [0, 0], 3, []), ([2, 3, 4], [4, 6, 7], 5, [0, 1]),
    ]:
        expected = []
        for i in range(len(weights) + 1):
            row = []
            subsets = [s for k in range(i + 1) for s in combinations(range(i), k)]
            for w in range(capacity + 1):
                row.append(max(sum(values[j] for j in s) for s in subsets if sum(weights[j] for j in s) <= w))
            expected.append(row)
        cases.append(('knapsack table', knapsack_table, (weights, values, capacity), expected))
        cases.append(('knapsack items', knapsack_items, (expected, weights, capacity), chosen))
    for x, y, sequence in [('ABCB', 'BDCAB', 'BCB'), ('', 'ABC', ''), ('ABC', '', ''),
                            ('AB', 'BA', 'A'), ('AAA', 'AA', 'AA'), ('ABC', 'XYZ', ''),
                            ('ABC', 'AC', 'AC'), ('ABC', 'ABC', 'ABC')]:
        def subsequences(s):
            return {''.join(s[j] for j in indices) for k in range(len(s)+1) for indices in combinations(range(len(s)), k)}
        expected = [[max(map(len, subsequences(x[:i]) & subsequences(y[:j])))
                     for j in range(len(y)+1)] for i in range(len(x)+1)]
        cases.append(('LCS table', lcs_table, (x, y), expected))
        cases.append(('LCS sequence', lcs_sequence, (expected, x, y), sequence))
    passed = unfinished = failed = 0
    for number, (name, function, args, expected) in enumerate(cases, 1):
        try:
            inputs = deepcopy(args)
            before = deepcopy(inputs)
            actual = function(*inputs)
            assert actual == expected, f'expected {expected!r}, got {actual!r}'
            assert inputs == before, 'input was modified'
        except NotImplementedError:
            unfinished += 1
            print(f'[TODO] {number}: {name}')
        except Exception as error:
            failed += 1
            print(f'[FAIL] {number}: {name}: {error}')
        else:
            passed += 1
            print(f'[PASS] {number}: {name}')
    print(f'{passed} passed; {unfinished} unfinished; {failed} failed')
    return int(passed != len(cases))


def check_flow(edmonds_karp):
    graphs = [
        ('lecture network', [[0, 10, 8, 0], [0, 0, 5, 7], [0, 0, 0, 10], [0, 0, 0, 0]]),
        ('diamond C=1000', [[0, 1000, 1000, 0], [0, 0, 1, 1000], [0, 0, 0, 1000], [0, 0, 0, 0]]),
        ('backward edge needed', [[0, 10, 0, 10, 0, 0], [0, 0, 10, 0, 10, 0], [0, 0, 0, 0, 0, 10],
                                  [0, 0, 10, 0, 0, 0], [0, 0, 0, 0, 0, 10], [0, 0, 0, 0, 0, 0]]),
        ('shared bottleneck', [[0, 10, 0, 10, 0, 0], [0, 0, 10, 0, 0, 0], [0, 0, 0, 0, 0, 10],
                               [0, 10, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0]]),
        ('edges both ways', [[0, 16, 13, 0, 0, 0], [0, 0, 10, 12, 0, 0], [0, 4, 0, 0, 14, 0],
                             [0, 0, 9, 0, 0, 20], [0, 0, 0, 7, 0, 4], [0, 0, 0, 0, 0, 0]]),
        ('sink unreachable', [[0, 5, 0, 0], [0, 0, 0, 0], [0, 0, 0, 5], [0, 0, 0, 0]]),
        ('single edge', [[0, 42], [0, 0]]),
    ]
    passed = unfinished = failed = 0
    for number, (name, capacity) in enumerate(graphs, 1):
        n, s, t = len(capacity), 0, len(capacity) - 1
        middle = range(1, n - 1)
        cuts = [{s, *side} for k in range(n - 1) for side in combinations(middle, k)]
        expected = min(sum(capacity[u][v] for u in S for v in range(n) if v not in S) for S in cuts)
        try:
            inputs = deepcopy(capacity)
            total, flow = edmonds_karp(inputs, s, t)
            assert total == expected, f'expected flow {expected}, got {total}'
            assert inputs == capacity, 'input was modified'
            assert len(flow) == n and all(len(row) == n for row in flow), 'flow matrix has the wrong size'
            for u in range(n):
                for v in range(n):
                    assert 0 <= flow[u][v] <= capacity[u][v], f'edge ({u}, {v}) is over capacity'
            for u in middle:
                assert sum(row[u] for row in flow) == sum(flow[u]), f'vertex {u} does not pass on its flow'
            assert sum(flow[s]) - sum(row[s] for row in flow) == total, 'flow leaving s does not match'
        except NotImplementedError:
            unfinished += 1
            print(f'[TODO] {number}: {name}')
        except Exception as error:
            failed += 1
            print(f'[FAIL] {number}: {name}: {error}')
        else:
            passed += 1
            print(f'[PASS] {number}: {name}')
    print(f'{passed} passed; {unfinished} unfinished; {failed} failed')
    return int(passed != len(graphs))
