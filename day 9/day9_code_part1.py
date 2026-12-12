from collections import deque
lines = [line for line in open('day9_input.txt').read().splitlines() if line]
H, W = len(lines), len(lines[0])
shapes = '|-F7LJ'
masks = [5, 10, 6, 12, 3, 9]   # up=1, right=2, down=4, left=8
btime = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]

present = [[False] * 4 for _ in range(64)]
absent = [[False] * 4 for _ in range(64)]
for dom in range(64):
    for d in range(4):
        bit = 1 << d
        for i, m in enumerate(masks):
            if dom & (1 << i):
                if m & bit:
                    present[dom][d] = True
                else:
                    absent[dom][d] = True
possible = [[0] * W for _ in range(H)]
for r in range(H):
    for c in range(W):
        ch = lines[r][c]
        if ch == '.':
            possible[r][c] = 63
        elif ch != '#':
            possible[r][c] = 1 << shapes.index(ch)
queue = deque()
inq = [bytearray(W) for _ in range(H)]
for r in range(H):
    for c in range(W):
        if lines[r][c] != '#':
            queue.append((r, c))
            inq[r][c] = 1
while queue:
    r, c = queue.popleft()
    inq[r][c] = 0
    kept = 0
    for i, m in enumerate(masks):
        if not (possible[r][c] & (1 << i)):
            continue
        ok = True
        for d, (dr, dc) in enumerate(dirs):
            nr, nc = r + dr, c + dc
            if not (0 <= nr < H and 0 <= nc < W) or lines[nr][nc] == '#':
                if m & (1 << d):
                    ok = False
                    break
            else:
                opp = (d + 2) & 3
                nb = possible[nr][nc]
                if m & (1 << d):
                    if not present[nb][opp]:
                        ok = False
                        break
                else:
                    if not absent[nb][opp]:
                        ok = False
                        break
        if ok:
            kept |= 1 << i
    if kept != possible[r][c]:
        possible[r][c] = kept
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if 0 <= nr < H and 0 <= nc < W and lines[nr][nc] != '#' and not inq[nr][nc]:
                queue.append((nr, nc))
                inq[nr][nc] = 1
total = 0
for r in range(H):
    for c in range(W):
        if lines[r][c] == '#':
            continue
        b = possible[r][c]
        if b and (b & (b - 1)) == 0:
            total += btime[shapes[b.bit_length() - 1]] * (1 + r + 1000 * c)
print(total)