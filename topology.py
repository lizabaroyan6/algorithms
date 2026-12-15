from collections import deque

n = 6
edges = [(5, 2), (5, 0), (4, 0), (4, 1), (2, 3), (3, 1)]

graph = [[] for _ in range(n)]
indegree = [0] * n
for u, v in edges:
    graph[u].append(v)
    indegree[v] += 1

queue = deque()
for i in range(n):
    if indegree[i] == 0:
        queue.append(i)

order = []
while queue:
    u = queue.popleft()
    order.append(u)
    for v in graph[u]:
        indegree[v] -= 1
        if indegree[v] == 0:
            queue.append(v)

if len(order) == n:
    print("Topological order:", order)
else:
    print("Graph has a cycle")