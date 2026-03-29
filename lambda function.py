'''
def issqure(num):
    return num**2
res=issqure(5)
print(res)


res=lambda a,b:a/b
print(res(10,20))

res=lambda a,b=10:a+b
print(res(20))

res=lambda *args:sum(args)
print(res(1,2,9))

add=lambda *a:sum(a)
res=add(1,2,3)
print(res)

from functools import reduce
x=[1,2,3,4,5]
res=reduce(lambda a,b:a*b,x)
print(res) 
'''
res=list(map(int,input().split()))
print(res)
