from collections import Counter
with open("day1_input.txt") as f:
    ids = [int(x) for x in f.read().split()]
c = Counter(ids)
bottom = sorted(c.items(), key=lambda kv: (kv[1], kv[0]))[:3]
product = bottom[0][0] * bottom[1][0] * bottom[2][0]
print(bottom)
print(product)