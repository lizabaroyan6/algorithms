from collections import deque
import heapq


network = {
    'A': {'C': 4, 'E': 7},
    'B': {'C': 2, 'D': 6},
    'C': {'A': 4, 'B': 2, 'D': 3},
    'D': {'C': 3, 'B': 6, 'G': 2},
    'E': {'A': 7, 'F': 5},
    'F': {'E': 5, 'G': 4},
    'G': {'D': 2, 'F': 4, 'H': 3},
    'H': {'G': 3}
}

positions = {
    'A': (0, 2), 'B': (3, 4), 'C': (3, 2), 'D': (6, 2),
    'E': (0, 0), 'F': (3, 0), 'G': (6, 0), 'H': (6, -2)
}


def bfs(graph, start, goal):
    visited = set([start])
    queue = deque([(start, [start], 0)])   

    while queue:
        node, path, distance = queue.popleft()

        if node == goal:
            return path, distance

        for neighbor, weight in graph[node].items():
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor], distance + weight))

    return None,None


def dfs(graph, start, goal, visited=None, path=None, distance=0):
    if visited is None:
        visited = set()
        path = [start]

    visited.add(start)

    if start == goal:
        return path, distance

    for neighbor, weight in graph[start].items():
        if neighbor not in visited:
            result_path, result_distance = dfs(
                graph, neighbor, goal, visited, path + [neighbor], distance + weight
            )
            if result_path:                
                return result_path, result_distance

    return None,None

def heuristic(a, b, positions):
    (x1, y1) = positions[a]
    (x2, y2) = positions[b]
    return ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5


def a_star(graph, start, goal, positions):
    open_set = [(0, start, [start], 0)]     
    g_score = {start: 0}

    while open_set:
        current_f, current, path, distance = heapq.heappop(open_set)

        if current == goal:
            return path, distance

        for neighbor, weight in graph[current].items():
            tentative_g = g_score[current] + weight

            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                g_score[neighbor] = tentative_g
                f_score = tentative_g + heuristic(neighbor, goal, positions)
                heapq.heappush(open_set, (f_score, neighbor, path + [neighbor], tentative_g))

    return None,None


bfs_path, bfs_distance = bfs(network, 'A', 'H')
dfs_path, dfs_distance = dfs(network, 'A', 'H')
astar_path, astar_distance = a_star(network, 'A', 'H', positions)

print("BFS:", bfs_path, bfs_distance,)
print("DFS:", dfs_path,  dfs_distance)
print("A*: ", astar_path,  astar_distance)