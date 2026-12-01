"""Complete the four Lab 11 TODOs. Keep inputs unchanged."""


def knapsack_table(weights, values, capacity):
    """Return optimal values for every item prefix and capacity."""
    # TODO 1.2A: implement the corresponding README pseudocode
    raise NotImplementedError("Complete knapsack_table")


def knapsack_items(dp, weights, capacity):
    """Return increasing item indices; skip the current item on ties."""
    # TODO 1.2B: implement the corresponding README pseudocode
    raise NotImplementedError("Complete knapsack_items")


def lcs_table(x, y):
    """Return LCS lengths for all pairs of prefixes."""
    # TODO 2.2A: implement the corresponding README pseudocode
    raise NotImplementedError("Complete lcs_table")


def lcs_sequence(c, x, y):
    """Return one LCS, moving up on mismatch ties."""
    # TODO 2.2B: implement the corresponding README pseudocode
    raise NotImplementedError("Complete lcs_sequence")


if __name__ == "__main__":
    from lab_checks import check_dp

    raise SystemExit(check_dp(knapsack_table, knapsack_items, lcs_table, lcs_sequence))
