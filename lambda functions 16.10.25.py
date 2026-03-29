#adding numbers:
'''
add=lambda x,y:x+y
print(add(10,5))

sque=lambda x:x**2
print(sque(5))

even=lambda x:'even' if x%2==0 else'odd'
print(even(7))

'''
#adding:
'''
add=lambda x,y:x+y
print(add(10,20))
'''
'''
squre=lambda x:x**2
print(squre(5))
'''
'''
check=lambda n:'even' if n%2==0 else 'odd'
print(check(10))
'''
'''
max_number= lambda x,y:'x is maximum' if x>y else 'yis maximum'
print(max_number(20,10))
'''
'''
s='venugopalx'
last=lambda x: x[-1]  
print(last(s))
'''
'''
s='anugopal'
string=lambda x:'yes' if x[0]=='a' else 'no'
print(string(s))
'''
'''
s='venugopal'
reverse=lambda x:x[::-1]
print(reverse(s))

x=[1,2,3,4]
squre=list(map(lambda a: a**2,x))
print(squre)

x=[1,2,3,4,5,6,7,8]
even=list(filter(lambda a: a%2==0,x))
print(even)

'''
#recurstion functions:

#1 claculate the factorial of a given number using recurstion
'''
def isfun(n):
    if n==0:
        return 1
    else:
        return n*isfun(n-1)
res=isfun(5)
print(res)
'''
#2 writen python function and generate nth fibonacci number using recurstion:
'''
def isfun(n):
    if n<=1:
        return n
    return isfun(n-2)+isfun(n-1)

res=isfun(5-1)
print(res)
'''
'''
n=int(input('enter a number'))
a,b=0,1

for i in range(0,n+1):
    print(a,end=' ')
    a,b=b,a+b
'''
#sum of digits of a numbers using the recursive function:
'''
def fun(n):
    if n==0:
        return n
    else:
        return n+fun(n-1)
res=fun(5)
print(res)
'''
#print the pattern by using recursive function:
'''
def fun(n):
    if n==0:
        print(0)
    else:
        print(n)
        return fun(n-1)
    r=n+1
    def dis(r):
        if r==5:
            return 5
        else:
           print(r)
           return dis(n+1)
    print(dis(5))
fun(5)
'''
'''
def fun(n):
    print(n,end=' ')
    if n==0:
        return 0
    fun(n-1)
    print(n,end=' ')
fun(5)   
'''
#find the sum of elements ina list using recurstion function:
'''
s=[1,2,3,4,5]
res=s.pop()
s=0
s+=res
print(res)
print(s)
'''
'''
s=[1,2,3,4,5]
s1=0
def fun(s):
    for i in range(len(s)-1):
        if s[i]==s[-1]:
            return i
        else:
            res=s.pop()
            fun(len(s)-1)
        s1=res+s1
        print(s1)
fun(s)
'''
'''
s=[1,2,3,4,5]
def fun(s,i=0):
    if i==len(s):
        return 0
    else:
        return s[i]+fun(s,i+1)
res=fun(s)
print(res)
'''
#inheritance:

class Animal:
    def sound(self):
        print('Animals are naturally sounding')

class Dog(Animal):
    def make_sound(self):
        print('Dog was sounding Bhow! Bhow!')

class Cat(Animal):
    def s_sound(self):
        print('Cat was sounding meow! meow!')

obj=Dog()
obj.sound()
obj.make_sound()
print()
obj1=Cat()
obj1.s_sound()
obj1.sound()


