
class Animal:
    def __init__(self,a,b):
        print('nothing')
        self.a=a
        self.b=b
     
    def sound(self):
        print('animals are sounding')

class Dog(Animal):
    def __init__(self,c,d):
        print('dog was sounding bhow! bhow!')
        super().__init__(c,d)
    def cat(self):
        print('cat was sounding meow! meow!')
        super().sound()
obj1=Dog(10,20)
obj1.cat()

'''
class Human:
    def __init__(self,n,a):
        self.name=n
        self.age=a
    def info(self):
        print(self.name,self.age)
class Employee(Human):
    def __init__(self,n,a,empno,s):
        super().__init__(n,a)
        self.empno=empno
        self.salary=s

    def info(self):
        super().info()
        print(self.empno,self.salary)
class Manager(Employee):
    def __init__(self,n,a,empno,s,r):
        super().__init__(n,a,empno,s)
        self.rights=r

    def info(self):
        super().info()
        print(self.rights)
obj=Manager('venu',21,1,227253,'fine')
obj2=Employee('venu',21,1,227253)
obj1=Human('venu',23)
obj.info()
print()
obj1.info()
print()
obj2.info()
'''




