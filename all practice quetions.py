'''
#1
#Write a program to check if a number is positive, negative or zero.
n=int(input('enter a number'))
if n<0:
    print('negative number')
elif n>0:
    print('positive number')
else:
    print('zero')

#2
#Write a program to check if a number is even or odd.
n=int(input('enter a number'))
if n%2==0:
    print('even number')
else:
    print('odd number')

#3
#Accept 3 numbers from user and print the largest number.
a=10
b=50
c=30
if a>b:
    print('a is large',a)
elif b>c:
    print('b is the large',b)
else:
    print('c is large number ',c)

#4
#Write a program to check if a year is leap year or not.
year=int(input('enter a year'))
if year%4==0 and year%400==0:
    print('leap year')
else:
    print('not a leap year')

#5
#A shop gives discount:
#If bill > 500 → 20% discount
#If bill > 200 → 10% discount
#Else no discount
#Calculate final bill.

bill=int(input('enter bill'))
if bill>=500:
    print('20% discount ')
elif bill >=200 and bill<=500:
    print('10% discount')
elif bill<200:
    print('no discount')
else:
    print('calucution the bill',bill)

#loops:
#1
#Print numbers from 1 to 10 using for loop.
for i in range(1,11):
    print(i,end=' ')

#2
#Print all even numbers between 1 and 50.
n=int(input('enter a number'))
for i in range(1,n+1):
    if i%2==0:
        print(i,end=' ')

#3
#Find the sum of first n natural numbers.
n=int(input('enter a number'))
sum=0
for i in range(1,n+1):
    if i>0:
        sum=sum+i
print(sum)

#4
#Print the multiplication table of a number (example: table of 7).
n=int(input('enter a number'))
for i in range(1,11):
   print(n,'*',i,'=',i * n)

#5
#Find factorial of a number using loop.
n=int(input('enter a number'))
factorial=1
for i in range(1,n+1):
    factorial=factorial*i
print('factorial of a number is',factorial)

#6
#Print Fibonacci series up to n terms.
n=int(input('enter a number'))
a=0
b=1
c=a+b
for i in range(0,n+1):
    c=a+b
    a=b
    b=c
    print('fibbonacci number is',c)

#7
#Reverse a number using loop (e.g., 123 → 321).
n=int(input('enter a number'))
bkp=n
reverse=0
while n>0:
    rev=n%10
    reverse=10*reverse+rev
    n=n//10
print('reverse number is',reverse)

#functions:
#1
#Write a function to calculate square of a number.
def issquere(n):
    squere=n**2
    return squere
print(issquere(8))

#2
#Write a function to return maximum of 3 numbers.
def maxofnumbers(a,b,c):
    if a>b:
        return 'maximum a'
    elif b>c:
        return 'maximum b'
    return 'maximum c'
res=maxofnumbers(100,30,70)
print(res)

#3
#Write a function to check if a number is prime or not.
def isprime(n):
    for i in range(2,n//2+1):
        if n%i==0:
            return 'not prime'
    return 'prime number'
res=isprime(19)
print(res)

#4
#Write a function to count vowels in a string
def isvowel(s):
    vowel='AEIOUaeiou'
    count=0
    for i in s:
        if i in vowel:
            count=count+1
    return count
res=isvowel('manisha')
print(res)

#5
#Write a function to check if a string is palindrome.
def ispalindrome(s):
    reverse=''
    for i in s:
        reverse=i+reverse
        if reverse==s:
            return 'pallindrome'
    return 'not pallindrome'
res=ispalindrome('racecar')
print(res)

#6
#Write a function that takes a list and returns sum of all elements.
def issum(li):
    sum_no=0
    for i in li:
        sum_no=sum_no+i
    return sum_no
res=issum([1,2,3,4,5,5])
print(res)

#lists:
#1
#Find the largest and smallest element in a list.
list1=[1,2,3,4,6,9]
max_number=float('-inf')
min_number=float('+inf')
for i in list1:
    if i>max_number:
        max_number=i
    if i<min_number:
        min_number=i
print('maximum number is',max_number)
print('minimum number is',min_number)

#2
#Write a program to remove duplicates from a list.
list1=[1,2,3,4,2,4,6,7]
new_list=[]
for i in list1:
    if i not in new_list:
        new_list.append(i)
print(new_list)

#3
#Write a program to count frequency of each element in a list.
list1=[1,2,3,4,1,2,3,4,5]
count=0
for i in list1:
        count=count+i
print(count)
   

#Find the product of all elements in a tuple.
t=(1,2,3,4,5,2)
product=1
for i in t:
    product=product*i
print(product)

#Convert a tuple into list and list into tuple.
t=(1,2,3,4,5)
result=list((t))

print(tuple(result))

#Perform union, intersection, difference on two sets.
a={1,2,3}
b={4,3,5}
print(a|b)
print(a&b)
print(a-b)

#Remove duplicates from a list using set.
a=[1,2,3,4,1,2,3]
print(set(a))

#Write a program to find all prime numbers between 1 and 100.
n=2
count=0
while n<100:
    for i in range(2,n//2+1):
        if n%i==0:
            break
    else:
        print(n,end=' ')
        count=count+1
    n=n+1
'''
n=int(input('enter a number'))
for num in range(2,n+1):
    for i in range(2,num//2+1):
        if num%i==0:
            break
    else:
        print(num,end=' ')
        '''
n = int(input("Enter limit: "))
for num in range(2, n+1):
    for div in range(2, num//2+1):
        if num % div == 0:
            break
    else:
        print(num, end=" ")


'''











