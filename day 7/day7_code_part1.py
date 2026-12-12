import re
from collections import defaultdict, deque
known = {}
rules = {}
waiting = defaultdict(list)
with open("day7_input.txt") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        m = re.fullmatch(r"(\w+) is at ([+-]?\d+),([+-]?\d+)", line)
        if m:
            name = m.group(1)
            known[name] = (int(m.group(2)), int(m.group(3)))
            continue
        m = re.fullmatch(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", line)
        if m:
            name = m.group(1)
            dx = int(m.group(2))
            dy = int(m.group(3))
            base = m.group(4)
            rules[name] = ("from", (dx, dy, base), (base,))
            waiting[base].append(name)
            continue
        m = re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line)
        if m:
            name = m.group(1)
            a = m.group(2)
            b = m.group(3)
            rules[name] = ("between", (a, b), (a, b))
            waiting[a].append(name)
            waiting[b].append(name)
q = deque(known)
while q:
    n = q.popleft()
    for name in waiting.get(n, []):
        if name in known:
            continue
        kind, data, deps = rules[name]
        if all(dep in known for dep in deps):
            if kind == "from":
                dx, dy, base = data
                bx, by = known[base]
                known[name] = (bx + dx, by + dy)
            else:
                a, b = data
                ax, ay = known[a]
                bx, by = known[b]
                known[name] = ((ax + bx) // 2, (ay + by) // 2)
            q.append(name)
print(known["SHOVEL"])