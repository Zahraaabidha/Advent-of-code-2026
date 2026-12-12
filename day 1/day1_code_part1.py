from collections import Counter
with open("day1_input.txt") as f:
    ids = [int(x) for x in f.read().split()]
c = Counter(ids)
top = c.most_common(3)
product = top[0][0] * top[1][0] * top[2][0]
print(top)
print(product)