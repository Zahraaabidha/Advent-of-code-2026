acc = 2026
with open("day11_input.txt") as f:
    for line in f:
        parts = line.split()
        if not parts:
            continue
        if len(parts) > 5:
            y = int(parts[8])
            if parts[7] == "<" and acc >= y:
                continue
            if parts[7] == ">" and acc <= y:
                continue
        if parts[2] == "acc":
            acc += int(parts[4])
        else:
            acc = int(parts[2]) - acc
print(acc)