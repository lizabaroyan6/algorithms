graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0],
    3: [1],
    4: [5],
    5: [4],
}

visited = set()
order = []


def dfs(u):
    visited.add(u)
    order.append(u)
    for v in graph[u]:
        if v not in visited:
            dfs(v)


dfs(0)
print("DFS order:", order)

visited = set()
count = 0
for node in graph:
    if node not in visited:
        dfs(node)
        count += 1
print("Components:", count)