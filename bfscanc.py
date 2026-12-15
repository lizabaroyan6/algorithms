from collections import deque

grid = [
    "S..#...",
    ".#...#.",
    ".#.....",
    "..##...",
    "#.#E.#.",
]

R = len(grid)
C = len(grid[0])
dr = [-1, 1, 0, 0]
dc = [0, 0, 1, -1]


def solve():
    for r in range(R):
        for c in range(C):
            if grid[r][c] == "S":
                start = (r, c)

    dist = [[-1] * C for _ in range(R)]
    dist[start[0]][start[1]] = 0
    queue = deque([start])

    while queue:
        r, c = queue.popleft()
        if grid[r][c] == "E":
            return dist[r][c]
        for i in range(4):
            nr = r + dr[i]
            nc = c + dc[i]
            if nr < 0 or nc < 0 or nr >= R or nc >= C:
                continue
            if grid[nr][nc] == "#" or dist[nr][nc] != -1:
                continue
            dist[nr][nc] = dist[r][c] + 1
            queue.append((nr, nc))
    return -1


print(solve())