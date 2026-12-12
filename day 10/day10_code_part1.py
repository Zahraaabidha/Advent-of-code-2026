from collections import deque
BIG = 10**18

def hungarian(cost):
    n = len(cost)
    m = len(cost[0])
    row_pot = [0] * (n + 1)
    col_pot = [0] * (m + 1)
    match = [0] * (m + 1)
    prev = [0] * (m + 1)
    for i in range(1, n + 1):
        match[0] = i
        j0 = 0
        minv = [BIG] * (m + 1)
        used = [False] * (m + 1)
        while True:
            used[j0] = True
            i0 = match[j0]
            delta = BIG
            j1 = 0
            for j in range(1, m + 1):
                if not used[j]:
                    cur = cost[i0 - 1][j - 1] - row_pot[i0] - col_pot[j]
                    if cur < minv[j]:
                        minv[j] = cur
                        prev[j] = j0
                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j
            for j in range(m + 1):
                if used[j]:
                    row_pot[match[j]] += delta
                    col_pot[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if match[j0] == 0:
                break
        while True:
            j1 = prev[j0]
            match[j0] = match[j1]
            j0 = j1
            if j0 == 0:
                break
    return -col_pot[0]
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
    robots = []
    shelters = []
    for r in range(h):
        for c in range(w):
            if grid[r][c] == "@":
                robots.append((r, c))
            elif grid[r][c] == "S":
                shelters.append((r, c))
    R = len(robots)
    S = len(shelters)
    if R == 0:
        continue
    dist = [[BIG] * S for _ in range(R)]
    for i, (sr, sc) in enumerate(robots):
        d = [[-1] * w for _ in range(h)]
        d[sr][sc] = 0
        q = deque([(sr, sc)])
        while q:
            r, c = q.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr = r + dr
                nc = c + dc
                if 0 <= nr < h and 0 <= nc < w and grid[nr][nc] != "#" and d[nr][nc] == -1:
                    d[nr][nc] = d[r][c] + 1
                    q.append((nr, nc))
        for j, (tr, tc) in enumerate(shelters):
            if d[tr][tc] != -1:
                dist[i][j] = d[tr][tc]
    size = max(R, S)
    cost = [[0] * size for _ in range(size)]
    for i in range(R):
        for j in range(S):
            cost[i][j] = dist[i][j]
    if R > S:
        for i in range(R):
            for j in range(S, size):
                cost[i][j] = BIG
    product *= hungarian(cost)
print(product)