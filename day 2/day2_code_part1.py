d = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
pos = total = 0
for c in ''.join(open("day2_input.txt").read().split()):
    step = (d[c] - pos % 6) % 6 or 6
    pos += step
    total += step
print(total)