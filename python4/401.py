def squares(a):
    for i in range (1 ,a+1):
        yield i*i

a=int(input())

for r in squares(a):
    print(r)
    
