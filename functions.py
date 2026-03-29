
#displaying function:
'''
def isdisplay():
    print('Hi Frieds')
isdisplay()
'''

#passing the parameters:
'''
def isadding(a,b):
    return a+b
res=isadding(10,30)
print(res)
'''

#passing the keyword arguments:
'''
def isadd(a=10,b=10):
    return a+b
res=isadd(20,30)
print(res)
'''

#doctstring:
'''
def isstring(s):
     #this is venugopal
    return s
print(10)
'''
#local scope:
'''
y=20
def isdisplay():
    x=100       #local scope
    return x+y
print(isdisplay())
'''
#non local scope :
'''
z=200   #global scope
def isdisplay():
    y=100   #non-local scope
    def inner(t):
        x=200  # local scope
        return (y+x+z)
    return inner()
res=isdisplay()
print(res)
'''
# global scope:
'''
x=200   #global scope
def add():
    y=100  #local scope
    return (x+y)
res=add()
print(res)
'''
#built in scope:
'''
def isfun():
    print('Hi Friends')
isfun()
'''
#ACCESSING THE GLOBAL SCOPE IN SIDE THE FUNCTION:
'''
x=100
def isdisplay():
    x=200
    return x
print(isdisplay())
'''
'''
x=10
def isfun():
    y=30
    z=20
    return x+y+z
print(isfun())
'''
#non local scope in python:
'''
x=10
def isfun():
    global x
    x=100
    def inner():
        return x
    return inner()
print(isfun())
'''
'''
x=10
def display():
    global x
    x=20
    y=30
    def inner():
        global x
        nonlocal y
        x=40
        y=50
        z=60
        print(x)
        print(y)
        print(z)
    inner()
    print(x)
    print(y)
display()
print(x)
'''
#non-local variables in nested functions:
'''
def display():
    x=10
    y=30
    def inner():
        nonlocal y][
        y=20
        print(x+y)
    inner()
res=display()
'''
#lambda functions:
'''
j=[1,2,3,4,5]
s=list(map(lambda x:x**2,j))
print(s)
'''
'''
s=lambda n:n**2
print(s(10))-=
'''
'''
s=lambda a,b:a+b
print(s(10,20))
'''
'''
import copy
x=[[1,2],[3,4],5]
y=copy.deepcopy(x)
print(y)
print(id(x))
print(id(y))
print()
print(id(x[2]))
print(id(y[2]))
'''
'''
i = (1,2,3)
j = i
print(i)
print(j)
'''
'''
import copy
x=[[1,2,3,4,5],7,8,9]
y=copy.deepcopy(x)

print(id(y))
print(id(x))
print('---------------')
print(id(x[0]))
print(id(y[0]))
'''
import copy
x = (1,[2,3],4)
y = copy.copy(x)
print(id(x))
print(id(y))
print()
print(id(x[1]))
print(id(y[1]))
print(id(x[0]))
print(id(y[0]))







