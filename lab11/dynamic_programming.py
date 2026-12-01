"""Complete the four Lab 11 TODOs. Keep inputs unchanged."""


def knapsack_table(weights, values, capacity):
    """Return optimal values for every item prefix and capacity."""
    dp = [[0] * (capacity + 1) for _ in range(len(weights) + 1)]
    for i in range(1, len(weights) + 1):
        weight = weights[i - 1]
        value = values[i - 1]
        for w in range(1, capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if weight <= w:
                dp[i][w] = max(dp[i][w], value + dp[i - 1][w - weight])
    return dp


def knapsack_items(dp, weights, capacity):
    """Return increasing item indices; skip the current item on ties."""
    chosen = []
    w = capacity
    for i in range(len(weights), 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen.append(i - 1)
            w -= weights[i - 1]
    chosen.reverse()
    return chosen


def lcs_table(x, y):
    """Return LCS lengths for all pairs of prefixes."""
    c = [[0] * (len(y) + 1) for _ in range(len(x) + 1)]
    for i in range(1, len(x) + 1):
        for j in range(1, len(y) + 1):
            if x[i - 1] == y[j - 1]:
                c[i][j] = c[i - 1][j - 1] + 1
            else:
                c[i][j] = max(c[i - 1][j], c[i][j - 1])
    return c


def lcs_sequence(c, x, y):
    """Return one LCS, moving up on mismatch ties."""
    i = len(x)
    j = len(y)
    letters = []
    while i > 0 and j > 0:
        if x[i - 1] == y[j - 1]:
            letters.append(x[i - 1])
            i -= 1
            j -= 1
        elif c[i - 1][j] >= c[i][j - 1]:
            i -= 1
        else:
            j -= 1
    letters.reverse()
    return "".join(letters)


if __name__ == "__main__":
    from lab_checks import check_dp

    raise SystemExit(check_dp(knapsack_table, knapsack_items, lcs_table, lcs_sequence))
