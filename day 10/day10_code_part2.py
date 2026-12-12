import heapq
from collections import deque
from itertools import combinations
with open("day10_input.txt") as f:
    data = f.read()

regions = []
cur = []
for line in data.splitlines():
    if line.strip() == "":
        if cur:
            regions.append(cur)
            cur = []
    else:
        cur.append(line)
if cur:
    regions.append(cur)
product = 1
for grid in regions:
    h = len(grid)
    w = len(grid[0])
    n = h * w
    robots = [r * w + c for r in range(h) for c in range(w) if grid[r][c] == "@"]
    shelters = [r * w + c for r in range(h) for c in range(w) if grid[r][c] == "S"]
    if not robots:
        continue
    deltas = ((-1, 0), (1, 0), (0, -1), (0, 1))
    move = [[-1] * n for _ in range(4)]
    for r in range(h):
        for c in range(w):
            if grid[r][c] == "#":
                continue
            cell = r * w + c
            for d, (dr, dc) in enumerate(deltas):
                nr = r + dr
                nc = c + dc
                if 0 <= nr < h and 0 <= nc < w and grid[nr][nc] != "#":
                    move[d][cell] = nr * w + nc
    dist = [-1] * n
    q = deque()
    for cell in shelters:
        dist[cell] = 0
        q.append(cell)
    while q:
        cell = q.popleft()
        for d in range(4):
            nb = move[d][cell]
            if nb != -1 and dist[nb] == -1:
                dist[nb] = dist[cell] + 1
                q.append(nb)
    start = tuple(sorted(robots))
    targets = set(combinations(sorted(shelters), len(robots)))
    if start in targets:
        continue
    col = [i % w for i in range(n)]
    def heuristic(state):
        return max(dist[cell] for cell in state)
    g_score = {start: 0}
    heap = [(heuristic(start), 0, start)]
    visited = set()
    answer = -1
    while heap:
        _, g, state = heapq.heappop(heap)
        if state in visited:
            continue
        visited.add(state)
        if state in targets:
            answer = g
            break
        for direction in range(4):
            if direction == 0:
                order = state
            elif direction == 1:
                order = state[::-1]
            else:
                order = sorted(state, key=col.__getitem__, reverse=direction == 3)
            taken = []
            nxt = []
            for cell in order:
                target = move[direction][cell]
                if target != -1 and target not in taken:
                    p = target
                else:
                    p = cell
                taken.append(p)
                nxt.append(p)
            nxt.sort()
            key = tuple(nxt)
            if key in visited:
                continue
            ng = g + 1
            if ng < g_score.get(key, 10**18):
                g_score[key] = ng
                heapq.heappush(heap, (ng + heuristic(key), ng, key))
    assert answer != -1
    product *= answer
print(product)