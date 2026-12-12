import re
from collections import deque
btns = re.findall(r"\[(.+?)\]", open("day5_input.txt").read())
def press(v, b):
    if b == "oct":
        n = int(oct(v)[2:])
    elif b == "bksp":
        n = v // 10
    elif b[0] == "*":
        n = v * int(b[1:])
    elif b[0] == "/":
        n = v // int(b[1:])
    elif "->" in b:
        x, y = b.split("->")
        n = int(str(v).replace(x, y))
    elif v == 0:
        n = int(b)
    else:
        n = int(str(v) + b)
    return n if n < 10000 else v
seen = {0}
q = deque([0])
while q:
    v = q.popleft()
    for b in btns:
        n = press(v, b)
        if n not in seen:
            seen.add(n)
            q.append(n)
print(sum(seen))