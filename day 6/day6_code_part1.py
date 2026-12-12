import sys
from collections import deque, defaultdict
from pathlib import Path
INPUT = "day6_input.txt"

def load(path):
    g = defaultdict(set)
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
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
def grid_middle(g):
    corners = [n for n in g if len(g[n]) == 2]
    if len(corners) != 4:
        raise ValueError("not a rectangular grid")
    o = corners[0]
    d0 = bfs(o, g)
    far = max(corners, key=lambda c: d0[c])
    for c in corners:
        if c in (o, far):
            continue
        d1 = bfs(c, g)
        side = d0[c] + 1
        pos = {}
        for n in g:
            num = d0[n] - d1[n] + side - 1
            if num % 2:
                break
            x = num // 2
            y = d0[n] - x
            if x < 0 or y < 0:
                break
            pos[n] = (x, y)
        else:
            w = max(p[0] for p in pos.values()) + 1
            h = max(p[1] for p in pos.values()) + 1
            if len(pos) == w * h:
                xs = [w // 2] if w % 2 else [w // 2 - 1, w // 2]
                ys = [h // 2] if h % 2 else [h // 2 - 1, h // 2]
                look = {p: n for n, p in pos.items()}
                return [look[(x, y)] for x in xs for y in ys]
    raise ValueError("not a rectangular grid")
def main():
    g = load(INPUT)
    mids = grid_middle(g)
    print(mids[0] if len(mids) == 1 else f"no unique middle: {mids}")

if __name__ == "__main__":
    main()