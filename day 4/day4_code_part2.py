def fits(known, k):
    fixed = {}
    for i, ch in known:
        j = i % k
        if j in fixed and fixed[j] != ch:
            return False
        fixed[j] = ch
    return True
def main():
    with open("day4_input.txt") as f:
        s = ''.join(f.read().split())
    known = [(i, ch) for i, ch in enumerate(s) if ch != '?']
    for k in range(1, len(s) + 1):
        if fits(known, k):
            print(k)
            return
if __name__ == "__main__":
    main()