from collections import deque, defaultdict
from pathlib import Path
INPUT = "day6_input.txt"
ANCHORS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
TARGET = 2026

SYMS = [
    lambda x, y: (x, y),  lambda x, y: (x, -y),
    lambda x, y: (-x, y), lambda x, y: (-x, -y),
    lambda x, y: (y, x),  lambda x, y: (y, -x),
    lambda x, y: (-y, x), lambda x, y: (-y, -x),
]
def load(path):
    g = defaultdict(set)
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        a, b = line.split("-", 1)
        a = int(a)
        g[a]
        for t in b.split(","):
            if t:
                v = int(t)
                g[a].add(v)
                g[v].add(a)
    return g
def bfs(s, g):
    d = {s: 0}
    q = deque([s])
    while q:
        n = q.popleft()
        for m in g[n]:
            if m not in d:
                d[m] = d[n] + 1
                q.append(m)
    return d
def coords(g):
    corners = [n for n in g if len(g[n]) == 2]
    o = corners[0]
    d0 = bfs(o, g)
    far = max(corners, key=lambda c: d0[c])
    c = next(c for c in corners if c != o and c != far)
    d1 = bfs(c, g)
    side = d0[c] + 1
    return {n: ((d0[n] - d1[n] + side - 1) // 2,
                d0[n] - (d0[n] - d1[n] + side - 1) // 2) for n in g}
def orient(pos):
    a, b, c = (pos[i] for i in (1, 2, 3))
    ta, tb, tc = (ANCHORS[i] for i in (1, 2, 3))
    for S in SYMS:
        sa = S(*a)
        dx, dy = ta[0] - sa[0], ta[1] - sa[1]
        if S(*b) == (tb[0] - dx, tb[1] - dy) and S(*c) == (tc[0] - dx, tc[1] - dy):
            def T(p):
                q = S(*p)
                return (q[0] + dx, q[1] + dy)
            return T
def main():
    g = load(INPUT)
    pos = coords(g)
    T = orient(pos)
    print(*T(pos[TARGET]))
main()