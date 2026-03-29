def decfun(f):
    def innerfun(x,y):
        output=x/y
        return output
    return innerfun8
@decfun
def issum(a,b):
    a=int(input('enter a number'))
    b=int(input('enter b number'))
    c=a+b
    return c
res=issum(100,50)
print(res)
