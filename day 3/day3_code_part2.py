from itertools import combinations
def count_squares(grid):
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    if rows > cols:
        grid = [''.join(col) for col in zip(*grid)]
        rows, cols = cols, rows
    trees = set()
    groups = [[], []]
    for y, line in enumerate(grid):
        for x, ch in enumerate(line):
            if ch == '#':
                trees.add(x * rows + y)
                groups[(x + y) % 2].append((x, y))
    total = 0
    for group in groups:
        for (x1, y1), (x2, y2) in combinations(group, 2):
            sx, sy = x1 + x2, y1 + y2
            dx, dy = x2 - x1, y2 - y1
            ax, ay = (sx - dy) // 2, (sy + dx) // 2
            bx, by = (sx + dy) // 2, (sy - dx) // 2
            if not (0 <= ax < cols and 0 <= ay < rows):
                continue
            if not (0 <= bx < cols and 0 <= by < rows):
                continue
            if ax * rows + ay in trees and bx * rows + by in trees:
                total += 1
    return total // 2
if __name__ == '__main__':
    with open('day3_input.txt') as f:
        grid = [line.strip() for line in f if line.strip()]
    print(count_squares(grid))