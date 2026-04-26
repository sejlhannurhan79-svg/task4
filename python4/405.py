def ggg(j):
    for i in range (j,-1,-1):
        yield i 

j=int(input())

for nn in ggg(j):
    print(nn)