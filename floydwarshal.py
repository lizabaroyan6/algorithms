INF = float("inf")

n = 4
edges = [(0, 1, 3), (1, 2, -2), (2, 3, 2), (0, 3, 10)]

dist = [[INF] * n for _ in range(n)]
for i in range(n):
    dist[i][i] = 0
for u, v, w in edges:
    dist[u][v] = w

for k in range(n):
    for i in range(n):
        for j in range(n):
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

for row in dist:
    print(row)

for i in range(n):
    if dist[i][i] < 0:
        print("Negative cycle")
        break