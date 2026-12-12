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
s = seed
n = 1
while len(s) < start + length - 1:
    s += s[n - 1:n - 1 + n][::-1]
    n += 1
print(s[start - 1:start - 1 + length])