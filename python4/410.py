def hhh(n, h):
    words = n
    for _ in range(h):
        for w in words:
            yield w

n = input()
h = int(input())

for nn in hhh(n, h):
    print(nn, end=" ")