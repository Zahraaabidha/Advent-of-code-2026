from pysat.solvers import Glucose4
from pysat.card import CardEnc, EncType
grid = [line for line in open('day9_input.txt').read().splitlines() if line]
H, W = len(grid), len(grid[0])
shapes = '|-F7LJ'
mask = [5, 10, 6, 12, 3, 9]   # up=1, right=2, down=4, left=8
btime = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]
cells = [(r, c) for r in range(H) for c in range(W) if grid[r][c] != '#']
pos = {rc: i for i, rc in enumerate(cells)}
n = len(cells)
nb = [[-1] * 4 for _ in range(n)]
for i, (r, c) in enumerate(cells):
    for d, (dr, dc) in enumerate(dirs):
        if (r + dr, c + dc) in pos:
            nb[i][d] = pos[(r + dr, c + dc)]
edge = {}
v = 0
for i in range(n):
    for d in range(4):
        j = nb[i][d]
        if j != -1 and (i, d) not in edge:
            v += 1
            edge[(i, d)] = v
            edge[(j, (d + 2) % 4)] = v
s = Glucose4()
for i, (r, c) in enumerate(cells):
    ch = grid[r][c]
    if ch == '.':
        inc = [edge[(i, d)] for d in range(4) if nb[i][d] != -1]
        if len(inc) < 2:
            s.add_clause([])
        else:
            cnf = CardEnc.equals(inc, 2, top_id=v, encoding=EncType.seqcounter)
            s.append_formula(cnf.clauses)
            v = max(v, max(abs(l) for cl in cnf.clauses for l in cl))
    else:
        want = mask[shapes.index(ch)]
        for d in range(4):
            if nb[i][d] == -1:
                if want & (1 << d):
                    s.add_clause([])
            else:
                s.add_clause([edge[(i, d)]] if want & (1 << d) else [-edge[(i, d)]])
for r in range(H - 1):
    for c in range(W - 1):
        if all((r + dr, c + dc) in pos for dr in (0, 1) for dc in (0, 1)):
            a = pos[(r, c)]
            b = pos[(r, c + 1)]
            cc = pos[(r + 1, c + 1)]
            d = pos[(r + 1, c)]
            s.add_clause([-edge[(a, 1)], -edge[(b, 2)], -edge[(cc, 3)], -edge[(d, 0)]])
while s.solve():
    model = set(m for m in s.get_model() if m > 0)
    adj = [[] for _ in range(n)]
    for i in range(n):
        for d in range(4):
            j = nb[i][d]
            if j != -1 and i < j and edge[(i, d)] in model:
                adj[i].append(j)
                adj[j].append(i)
    seen = [False] * n
    cycles = []
    for start in range(n):
        if seen[start]:
            continue
        cyc = [start]
        seen[start] = True
        prev, cur = -1, start
        while True:
            nxt = None
            for x in adj[cur]:
                if x != prev:
                    nxt = x
                    break
            if nxt is None or nxt == start or seen[nxt]:
                break
            seen[nxt] = True
            cyc.append(nxt)
            prev, cur = cur, nxt
        cycles.append(cyc)
    if len(cycles) == 1:
        total = 0
        for i, (r, c) in enumerate(cells):
            m = 0
            for d in range(4):
                if nb[i][d] != -1 and edge[(i, d)] in model:
                    m |= 1 << d
            total += btime[shapes[mask.index(m)]] * (1 + r + 1000 * c)
        print(total)
        break
    for cyc in cycles:
        if len(cyc) == n:
            continue
        s.add_clause([
            -edge[(cyc[k], next(d for d in range(4) if nb[cyc[k]][d] == cyc[(k + 1) % len(cyc)]))]
            for k in range(len(cyc))
        ])