'''
# Higher order function

def display():
    print('venu is good boy')
def show(f):
    print('sometimes')
    f()
show(display)
'''

#decorators :
 
def decfun(f):
    def innerfun():
        print('*'*22)
        f()
        print('*'*22)
    return innerfun
@decfun

def display():
    print('venugopal is good men')
display()
  
