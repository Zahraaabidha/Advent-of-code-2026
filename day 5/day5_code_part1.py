import re
with open("day5_input.txt") as f:
    data = f.read()
buttons = re.findall(r"\[(.+?)\]", data)
def apply(value, btn):
    if btn == "oct":
        return int(oct(value)[2:])
    elif btn == "bksp":
        s = str(value)
        return 0 if len(s) == 1 else int(s[:-1])
    elif btn.startswith("*"):
        return value * int(btn[1:])
    elif btn.startswith("/"):
        return value // int(btn[1:])
    elif "->" in btn:
        x, y = btn.split("->")
        return int(str(value).replace(x, y))
    elif value == 0:
        return int(btn)
    else:
        return int(str(value) + btn)
reachable = {0}
layer = {0}
for _ in range(3):
    nxt = set()
    for v in layer:
        for b in buttons:
            nxt.add(apply(v, b))
    reachable.update(nxt)
    layer = nxt
print(sum(reachable))