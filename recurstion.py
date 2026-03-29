'''
def isfact(n):
    if n==1:
        return 1 
    return n*isfact(n-1)
res=isfact(5)
print(res)

def isprime(n,d=2):
    if n%d==0:
        return False
    elif d<n//2:
        return isprime(n,d+1)
    else:
        return True
res=isprime(11)
print(res)

x=[[1,2],[3,4,5],6]
output=[]
def isflat(y):
    for i in y:
        if type(i)==list:
            isflat(i)
        else:
            output.append(i)
    return output
res=isflat(x)
print(res)

def isfibonacci(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        return isfibonacci(n-1)+isfibonacci(n-2)
    return isfibonacci
res=isfibonacci(7)
print(res)
'''
def fact(n):
    if n==0:
        return 1
    else:
        return n*fact(n-1)
res=fact(5)
print(res)





















