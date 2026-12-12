import sys, heapq
from collections import deque
from math import inf
def load(path):
    with open(path) as f:
        lines = [l.strip() for l in f]
    heads = [(i, l.split('"')[1]) for i, l in enumerate(lines) if l.startswith('Room "')]
    rooms = {}
    for k, (i, name) in enumerate(heads):
        j = heads[k + 1][0] if k + 1 < len(heads) else len(lines)
        parts, cur = [], []
        for l in lines[i + 1:j]:
            if l:
                cur.append(l)
            elif cur:
                parts.append(cur); cur = []
        if cur:
            parts.append(cur)
        rooms[name] = (parts[0], parts[1])  
    return rooms
def bfs(maze, start):
    h, w = len(maze), len(maze[0])
    sr, sc = start
    dist = [[-1]*w for _ in range(h)]
    dist[sr][sc] = 0
    q = deque([(sr, sc)])
    while q:
        r, c = q.popleft()
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nr, nc = r+dr, c+dc
            if 0 <= nr < h and 0 <= nc < w and maze[nr][nc] == '.' and dist[nr][nc] < 0:
                dist[nr][nc] = dist[r][c] + 1
                q.append((nr, nc))
    return dist
def doors(maze):
    h, w = len(maze), len(maze[0])
    return {
        'T': next((0, c)     for c in range(w) if maze[0][c] == '.'),
        'B': next((h-1, c)   for c in range(w) if maze[h-1][c] == '.'),
        'L': next((r, 0)     for r in range(h) if maze[r][0] == '.'),
        'R': next((r, w-1)   for r in range(h) if maze[r][w-1] == '.'),
    }
def leaf(maze):
    sides = ['L','R','T','B']
    d = doors(maze)
    mat = [[0]*4 for _ in range(4)]
    for i, a in enumerate(sides):
        dist = bfs(maze, d[a])
        for j, b in enumerate(sides):
            if i != j:
                r, c = d[b]
                x = dist[r][c]
                mat[i][j] = x if x >= 0 else inf
    return mat
def solve(room, level, rooms, memo):
    key = (room, level)
    if key in memo:
        return memo[key]
    if level == 0:
        return memo.setdefault(key, leaf(rooms[room][1]))
    rec, _ = rooms[room]
    n = len(rec)
    kids = {}
    for row in rec:
        for ch in row:
            if ch not in kids:
                kids[ch] = solve(ch, level-1, rooms, memo)
    flat = {ch: [kids[ch][i][j] for i in range(4) for j in range(4)] for ch in kids}
    cells = [flat[rec[r][c]] for r in range(n) for c in range(n)]
    row_of = [k // n for k in range(n*n)]
    col_of = [k %  n for k in range(n*n)]
    entries = (
        [4*(r*n)                for r in range(n)],   
        [4*(r*n + n-1) + 1      for r in range(n)],   
        [4*c + 2                for c in range(n)],   
        [4*((n-1)*n + c) + 3    for c in range(n)],   
    )
    mat = [[0]*4 for _ in range(4)]
    push, pop = heapq.heappush, heapq.heappop
    V = n*n*4
    for src in range(4):
        dist = [inf]*V
        pq = []
        for s in entries[src]:
            dist[s] = 0; push(pq, (0, s))
        while pq:
            d, u = pop(pq)
            if d != dist[u]:
                continue
            cell, side = u >> 2, u & 3
            m = cells[cell]
            b = side*4
            for other in range(4):
                if other == side:
                    continue
                nd = d + m[b + other]
                v = (cell << 2) | other
                if nd < dist[v]:
                    dist[v] = nd; push(pq, (nd, v))
            r, c = row_of[cell], col_of[cell]
            if   side == 1 and c+1 < n: v = (cell + 1) << 2
            elif side == 0 and c   > 0: v = ((cell - 1) << 2) | 1
            elif side == 3 and r+1 < n: v = ((cell + n) << 2) | 2
            elif side == 2 and r   > 0: v = ((cell - n) << 2) | 3
            else:                       v = None
            if v is not None and d + 1 < dist[v]:
                dist[v] = d + 1; push(pq, (d + 1, v))
        for dst in range(4):
            mat[src][dst] = min(dist[e] for e in entries[dst])
    memo[key] = mat
    return mat
if __name__ == '__main__':
    rooms = load('day12_input.txt')
    print(solve('T', 9, rooms, {})[0][1])