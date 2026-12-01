"""Complete the Lab 11 max-flow TODO. Keep inputs unchanged."""
from collections import deque


def bfs_path(residual, source, sink):
    """Provided: return parents along a fewest-edge path, or None."""
    parent = [None] * len(residual)
    parent[source] = source
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v in range(len(residual)):
            if parent[v] is None and residual[u][v] > 0:
                parent[v] = u
                if v == sink:
                    return parent
                queue.append(v)
    return None


def edmonds_karp(capacity, source, sink):
    """Return the maximum flow value and a matching flow matrix."""
    # TODO 3.2: implement the corresponding README pseudocode
    raise NotImplementedError("Complete edmonds_karp")


if __name__ == "__main__":
    from lab_checks import check_flow

    raise SystemExit(check_flow(edmonds_karp))
