
def jjj(n):
    for i in range (0,n+1):
        yield 2**i
n=int(input())

for num in jjj(n):
    print(num,end=" ")