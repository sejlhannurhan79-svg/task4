g = 0
n = 0

q = int(input())

for _ in range(q):
    scope, value = input().split()
    value = int(value)
    
    if scope == "global":
        g += value
    elif scope == "nonlocal":
        n += value
    # local ничего не меняет

print(g, n)