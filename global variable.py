'''
x=100
def outerfun():
    x=200
    def innerfun():
        nonlocal x
        x=300
        print(x)
    innerfun()
    print(x)
outerfun()
print(x)
'''
def outerfun():
    print('venu')
    def innerfun():
        print('gopi')
    return innerfun()
f=outerfun()
print(f)
f()
