def merge_intervals(intervals):
    if not intervals:
        return []
    intervals.sort()
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        last_start, last_end = merged[-1]
        if start <= last_end + 1:
            merged[-1] = (last_start, max(last_end, end))
        else:
            merged.append((start, end))
    return merged
intervals = [(2026, 2026)]
with open("day11_input.txt") as f:
    lines = [line.split() for line in f if line.strip()]
for parts in reversed(lines):
    is_add = parts[2] == "acc"
    val = int(parts[4]) if is_add else int(parts[2])
    has_cond = len(parts) > 5
    if has_cond:
        limit = int(parts[8])
        cond = parts[7]
    next_intervals = []
    for start, end in intervals:
        if not has_cond:
            if is_add:
                next_intervals.append((start - val, end - val))
            else:
                next_intervals.append((val - end, val - start))
            continue
        if cond == "<":
            fail_start = max(start, limit)
            if fail_start <= end:
                next_intervals.append((fail_start, end))
            if is_add:
                pass_end = min(end, limit + val - 1)
                if start <= pass_end:
                    next_intervals.append((start - val, pass_end - val))
            else:
                pass_start = max(start, val - limit + 1)
                if pass_start <= end:
                    next_intervals.append((val - end, val - pass_start))
        else:
            fail_end = min(end, limit)
            if start <= fail_end:
                next_intervals.append((start, fail_end))
            if is_add:
                pass_start = max(start, limit + val + 1)
                if pass_start <= end:
                    next_intervals.append((pass_start - val, end - val))
            else:
                pass_end = min(end, val - limit - 1)
                if start <= pass_end:
                    next_intervals.append((val - pass_end, val - start))
    intervals = merge_intervals(next_intervals)
print(sum(end - start + 1 for start, end in intervals))