INF = float("inf")

n = 5
edges = [(0, 1, 4), (0, 2, 5), (1, 2, -3), (2, 3, 2), (3, 4, 1)]


def bellman_ford(start):
    dist = [INF] * n
    dist[start] = 0

    for _ in range(n - 1):
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    for _ in range(n - 1):
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = -INF

    return dist


print(bellman_ford(0))

edges.append((4, 2, -5))
print(bellman_ford(0))