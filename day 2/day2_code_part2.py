colors = "roygbv"
with open("day2_input.txt") as f:
    prog = "".join(f.read().split())
left = {c: prog.count(c) for c in colors}
pos = 0
for _ in prog:
    for i in range(6):
        c = colors[(pos - i) % 6]
        if left[c]:
            left[c] -= 1
            pos += 6 - i
            break
print(pos)