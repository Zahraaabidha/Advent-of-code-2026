def min_instructions(line):
    n = len(line)
    known = [(i, ch) for i, ch in enumerate(line) if ch != '?']
    if not known:
        return 1
    if len({ch for _, ch in known}) == 1:
        return 1
    for k in range(2, n + 1):
        slots = {}
        good = True
        for i, ch in known:
            r = i % k
            if r in slots:
                if slots[r] != ch:
                    good = False
                    break
            else:
                slots[r] = ch
        if good:
            return k
    return n
def main():
    with open("day4_input.txt") as f:
        lines = [l.strip() for l in f if l.strip()]
    total = 0
    for line in lines:
        total += min_instructions(line)
    print(total)
if __name__ == "__main__":
    main()