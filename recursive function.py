#1).Write a recursive function to find the factorial of a number.
#Input:5
#Output:120
'''
def isfact(n):
    if n==1:
        return 1
    return n*isfact(n-1)
res=isfact(5)
print(res)
'''
#2).Write a recursive function to find the sum of first n natural numbers.
'''
def issum(n):
    if n==1:
        return 1
    return n+issum(n-1)
res=issum(5)
print(res)
# flatted list
x=[[1,2],[3,4],5]
output=[]
def isflat(y):
    for i in y:
        if type(i)==list:
            isflat(i)
        else:
            output.append(i)
    return output
res=isflat([[1,2],[3,4],5])
print(res)


n=int(input('enter a number'))
a,b=0,1
for i in range(n):
     print(a,end=' ')
     a,b=b,a+b

def isfibonacci(n,a=0,b=1):
    if a==0:
        print(a,b,end=" ")

    if n!=2:
        c=a+b
        print(c,end=" ")
        isfibonacci(n=n-1,a=b,b=c)
    return 
    
    
res=isfibonacci(7)

def isfibonacci(n,a=0,b=1):
    if a==0:
        print(a,b,end=' ')
    if n!=2:
        c=a+b
        print(c,end=' ')
        isfibonacci(n=n-1,a=b,b=c)
    return
res=isfibonacci(10)

def isreverse(s,s1=''):
    if len(s)!=len(s1):
        x=s[0]
        isreverse(s=s[1::],s1=x+s1)
    return isreverse
res=isreverse('venu')
print(res)
'''
















