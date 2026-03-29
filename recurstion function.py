'''
l= [1,[2,[3,4],5],6] 
def isflat(x,result=[]):
    for i in x:
        if  type(i)==list:
            isflat(i,result)
        else:
            result.append(i)
    return result
res=isflat(l)
print(res)
'''
'''
l= [1,[2,[3,4],5],6]
output=[]   
def isflat(x):
    for i in x:
        if type(i)==list:
            isflat(i)
        else:
            output.append(i)
res=isflat(l)
print(output)

#1)  Write a recursive function to reverse a string. 
#Input  : "hello" 
#Output  : "olleh"
'''
'''
a = 'hello'
def reversing(a):
    if len(a) == 0: #base
        return ''
    else:
        return reversing(a[1:])+a[0]
b = reversing(a)
print(b)
'''
    

#3)  Write a Python decorator that prints "Function started" before and "Function 
#ended" after a function runs. 
#output: 
#Function started 
#Hello! 
#Function ended
'''
def isfun1(fun):
    def inner():
        print('Function started')
        fun()
        print('Function ended')
    return inner
@isfun1
def isfun():
    print('Hello!')
isfun()
'''
#4)  Create a class BankAccount that represents a simple bank account. Implement methods 
#for deposit, withdrawal, and checking the account balance.
'''

class BankAccount:
    def __init__(self,d,w,c):
        self.deposit=d
        self.withdrawal=w
        self.checking=c

    def isdiposite(self):
        print(self.deposit)

    def iswithdrawal(self):
        print(self.withdrawal)

    def ischek(self):
        print(self.deposit-self.withdrawal)

obj1=BankAccount(1000,500,1)
obj1.isdiposite()
obj1.iswithdrawal()
obj1.ischek()
'''

#5)  Create a class Book that represents a book with attributes like title, author, and 
#publication year. Implement a method to display book details.
'''
class Book:
    def __init__(self,t,a,y):
        self.tittle=t
        self.author=a
        self.year=y

    def istittle(self):
        print(self.tittle)

    def isauthor(self):
        print(self.author)

    def isyear(self):
        print(self.year)
obj1=Book('RRR','RAJAMOULI',2022)
obj1.istittle()
obj1.isauthor()
obj1.isyear()
'''
#Decarator
'''
def show(fun):
    def inner():
        print('i am soo exited')
        fun()
        print('i am give my best')
    return inner()
@show
def display():
    print('This is interview time')
'''
def show(fun):
    def inner(x,y):
        print(x-y)
        fun(x,y)
    return inner
@show
def display(a,b):
    c=a+b
    print(c)
display(20,10)






