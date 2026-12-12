def popcount(n):
    return n.bit_count() if hasattr(int, 'bit_count') else bin(n).count('1')
def count_squares(grid):
    if not grid:
        return 0
    if len(grid) > len(grid[0]):
        grid = [''.join(col) for col in zip(*grid)]
    width = len(grid[0])
    rows = [int(row[::-1].replace('.', '0').replace('#', '1'), 2) for row in grid]
    active = [i for i, r in enumerate(rows) if popcount(r) > 1]
    total = 0
    for i, r1 in enumerate(active):
        bits1 = rows[r1]
        for r2 in active[i + 1:]:
            d = r2 - r1
            if d >= width:
                continue
            shared = bits1 & rows[r2]
            if popcount(shared) > 1:
                total += popcount(shared & (shared >> d))
    return total
if __name__ == '__main__':
    with open('day3_input.txt') as f:
        grid = [line.strip() for line in f if line.strip()]
    print(count_squares(grid))