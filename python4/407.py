def r(t):
    for i in range(len(t) - 1, -1, -1):
        yield t[i]

s = input()

for ch in r(s):
    print(ch, end="")