def nnn(a):
    for i in range (0,a+1,2):
        if i%2==0:
            yield i

a=int(input())

ggg=True
for num in nnn(a):
    if not ggg:
        print(",", end="")
    print(num, end="")
    ggg=False