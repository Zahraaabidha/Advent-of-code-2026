import re
import sympy as sp
from collections import defaultdict, deque
rules = []
graph = defaultdict(set)
for line in open("day7_input.txt"):
    line = line.strip()
    if not line:
        continue
    if m := re.fullmatch(r"(\w+) is at ([+-]?\d+),([+-]?\d+)", line):
        rules.append(("at", m[1], int(m[2]), int(m[3])))
    elif m := re.fullmatch(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", line):
        rules.append(("from", m[1], int(m[2]), int(m[3]), m[4]))
        graph[m[1]].add(m[4])
        graph[m[4]].add(m[1])
    elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
        rules.append(("between", m[1], m[2], m[3]))
        graph[m[1]].update([m[2], m[3]])
        graph[m[2]].update([m[1], m[3]])
        graph[m[3]].update([m[1], m[2]])
component = set()
queue = deque(["X"])
while queue:
    curr = queue.popleft()
    if curr not in component:
        component.add(curr)
        queue.extend(graph[curr])
vars_list = sorted(component)
var_map = {name: i for i, name in enumerate(vars_list)}
syms = [sp.Symbol(name) for name in vars_list]
eqs_x, eqs_y = [], []
for r in rules:
    if r[1] in component:
        if r[0] == "at":
            i = var_map[r[1]]
            eqs_x.append(sp.Eq(syms[i], r[2]))
            eqs_y.append(sp.Eq(syms[i], r[3]))
        elif r[0] == "from":
            i1, i2 = var_map[r[1]], var_map[r[4]]
            eqs_x.append(sp.Eq(syms[i1] - syms[i2], r[2]))
            eqs_y.append(sp.Eq(syms[i1] - syms[i2], r[3]))
        elif r[0] == "between":
            i1, i2, i3 = var_map[r[1]], var_map[r[2]], var_map[r[3]]
            eqs_x.append(sp.Eq(2 * syms[i1] - syms[i2] - syms[i3], 0))
            eqs_y.append(sp.Eq(2 * syms[i1] - syms[i2] - syms[i3], 0))
sol_x = list(sp.linsolve(eqs_x, syms))[0]
sol_y = list(sp.linsolve(eqs_y, syms))[0]
idx = var_map["X"]
print(sol_x[idx], sol_y[idx])