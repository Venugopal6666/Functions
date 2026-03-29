
'''
#1
n=int(input('enter a number'))
def evenorodd(n):
    for i in range(1,n+1):
        if i%2==0:
            return 'even'
        else:
            return 'odd'
res=evenorodd(n)
print(res)

#2
n=int(input('enter a number'))
def fizzbuzz(n):
    for i in range(1,n+1):
        if n%3==0 and n%5==0:
            return'fizzbuzz'
        elif n%3==0:
            return 'fizz'
        elif n%5==0:
            return 'buzz'
        else:
            return 'thank you'
res=fizzbuzz(n)
print(res)

#3
s=12321
def ispallindrome(st):
    reverse=''
    for i in str(st):
        reverse=i+reverse
    if reverse==str(st):
        return 'palindrome'
    else:
        return 'not palindrome'
res=ispallindrome(s)
print(res)

#4
n=2
count=0
while n<100:
    for i in range(2,n//2+1):
        if n%i==0:
            break
    else:
        print(n,end=" ")
        count=count+1
    n=n+1

n=int(input('enter a number'))
for n in range(2,n+1):
    for i in range(2,n//2+1):
        if n%i==0:
            break
    else:
        print(n,end=" ")

#5
n=int(input('enter a number'))
def gradesystem(num):
    if n>=90 and n<=100:
        return 'grade A'
    elif n>=70 and n<=89:
        return 'grade B'
    elif n>=50 and n<=69:
        return 'grade C'
    else:
        return 'Fail'
res=gradesystem(90)
print(res)

#6
n=int(input('enter a number'))
def isfactorial(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact
res=isfactorial(n)
print(res)

#7
n=int(input('enter a number'))
def sumofdigits(n):
    sum=0
    for i in range(1,n+1):
        res=n%10
        sum=sum+res
        n=n//10
    return sum
res=sumofdigits(n)
print(res)

#8
def isreverse(st):
    rev=''
    for ch in st:
        rev=ch+rev
    return rev
res=isreverse('raceca')
print(res)

#9
def isprime(n)6:
    for i in range(2,n//2+1):
        if n%i==0:
            return False
    return True
res=isprime(11)
print(res)

#10
s='venu'
def count_vowels(s):
    vowels='AEIOUaeiou'
    count=0
    for ch in s:
        if ch in vowels:
            count=count+1
    return count
res=count_vowels(s)
print(res)
'''
#11
def isstrong(n):
    bkp=n
    sum=0
    while n>0:
        remainder=n%10
        factorial=1
        while remainder>1:
            factorial=factorial*remainder
            remainder=remainder-1
        sum=sum+factorial
        n=n//10
    if sum==bkp:
        return 'strong number'
    return 'not a strong'
res=isstrong(147)
print(res)
        















        















