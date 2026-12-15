from collections import deque

graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2, 4],
    4: [3],
}


def bfs(start, end):
    queue = deque([start])
    prev = {start: None}
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if v not in prev:
                prev[v] = u
                queue.append(v)

    if end not in prev:
        return None
    path = []
    node = end
    while node is not None:
        path.append(node)
        node = prev[node]
    path.reverse()
    return path


print(bfs(0, 4))