def fff(a):
    for i in range(0,a+1):
        if i%3==0 and i%4==0:
            yield i

a=int(input())
for nn in fff(a):
    print(nn,end=" ")