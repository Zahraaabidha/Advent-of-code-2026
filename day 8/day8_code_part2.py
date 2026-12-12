import math
with open("day8_input.txt") as f:
    lines = [line.strip() for line in f if line.strip()]
seed = ""
start = 0
length = 0
for line in lines:
    if ":" in line:
        key, value = line.split(":", 1)
    else:
        key, value = "", line
    key = key.strip().lower()
    value = value.strip()
    if "seed" in key:
        seed = value
    elif "start" in key:
        start = int(value)
    elif "length" in key:
        length = int(value)
start += 100000000000000
password = ""
for i in range(length):
    pos = start + i
    while pos > len(seed):
        s = pos - len(seed)
        n = (math.isqrt(1 + 8 * s) - 1) // 2
        while n * (n + 1) // 2 < s:
            n += 1
        prev = len(seed) + (n - 1) * n // 2
        pos = 2 * n - (pos - prev)
    password += seed[pos - 1]
print(password)