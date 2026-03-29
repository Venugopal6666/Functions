'''
def temperature(f):
    return (f-32)*5/9

res=temperature(77)
print(res)
print(temperature(95))
'''
'''
def isfun(a,b):
    print(a+''+b)
isfun('venu','gopal')
'''
'''
def display(name='venugopal'):
    print('Hello',name)

display('gopi')
display('venu')
display()
'''
'''
def my_function(greeting, *names):
  for name in names:
    print(greeting, name)

my_function("Hello", "Emil", "Tobias", "Linus")
'''
'''
def display(gretings,*names):
    for name in names:
        print(gretings,name)
display('hi','venu','gopi','venugopal')
'''
'''
def display(*nums):
    if len(nums)==0:
        return 0
    max_num=nums[0]
    for num in nums:
        if num>max_num:
            max_num=num
    return max_num
print(display(10,20,3,4,5,2))
'''


