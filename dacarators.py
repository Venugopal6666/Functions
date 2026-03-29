'''
1).Write a Python decorator that prints "Function started" before and "Function ended" after a function runs.
output:
Function started
Hello!
Function ended

def decfun(f):
    def innerfun():
        print('function start')
        f()
        print('function ended')
    return innerfun
@decfun
def greetfun():
    print('Hello!')
greetfun()

'''
'''
3).Write a Python decorator that converts the output of a function to lowercase.
input: "ALICE"
Output: alice

def decfun(f):
    def innerfun():
        output=f().lower()
        return output
    return innerfun
@decfun
def isupper():
    return 'ALICE'
res=isupper()
print(res)
'''
'''
4).Write a Python decorator that converts the output of a function to uppercase.
Input: vcube
output: VCUBE

def decfun(f):
    def innerfun():
        output=f().upper()
        return output
    return innerfun
@decfun
def islower():
    return 'vcube'
res=islower()
print(res)
'''
'''
5).Write a Python decorator where capital letters become small, and small letters become capital letter.?
input: "HeLLo PyTHon WorLD"
output: hEllO pYthON wORld

'''
def decfun(f):
    def innerfun():
        import time
        output=f().swapcase()
        return output
    return innerfun
@decfun
def iscaptail():
    return 'HeLLo PyTHon WorLD'
res=iscaptail()
print(res)


























