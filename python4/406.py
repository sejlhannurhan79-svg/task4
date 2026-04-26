def nnn(n):
    a,b=0,1
    for _ in range (n):
        yield a
        a,b=b,a+b
n=int(input())

t=True
for kk in nnn(n):
    if not t:
        print(",",end="")
    print(kk,end="")
    t=False