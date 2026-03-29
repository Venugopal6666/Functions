#find maximum and minimum in list:
'''
x=[1,2,6,8,3,5,24,-32]
max_num=float('-inf')
min_num=float('+inf')
for i in x:
    if i>max_num:
        max_num=i
    elif i<min_num:
        min_num=i
print('maximum number is',max_num)
print('minimum number is',min_num)
'''
#Find the second largest element in a list.
'''
x=[37,38,7,383,32,74]
first=float('-inf')
second=float('-inf')
for i in x:
    if i>first:
        second=first
        first=i

    if i>second and i<first:
        second=i
print('aecond largest number is',second)
'''
#Remove duplicates from a list.
'''
x=[2,4,2,7,6,5,9,7,3]
output=[]
for i in x:
    if i not in output:
        output.append(i)
print(output)
'''
#method 2:
'''
x=[2,4,2,7,6,5,9,7,3]
print(list(set(x)))
'''
#Rotate a list by k positions.
'''
x=[1,2,3,4,6,5]
k=2
for i in x:
    output=x[-k:]+x[:-k]
print(output)
'''
#Sum of even numbers in a list.
'''
x=[2,4,44,23,7,12,9,8]
even_sum=0
for i in x:
    if i%2==0:
        even_sum=even_sum+i
print('even numbers sum is',even_sum)
'''
#Count vowels and consonants in a string
'''
s='venugopal'
vowels='AEIOUaeiou'
v_count=0
c_count=0
for i in s:
    if i in vowels:
        v_count+=1
    elif i not in vowels and i not in ' !@#$%&1234567890':
        c_count+=1
print('vowel count is',v_count)
print('consonants count is',c_count)
'''
#Check if two strings are anagrams.
'''
s1='listen'
s2='silent'
if sorted(s1)==sorted(s2):
    print('anagram')
else:
    print('not anagram')
'''
#Find the first non-repeating character in a string.
'''
s='madam'
output={}
for i in s:
    output[i]=s.count(i)
    if s.count(i)==1:
        print(i)
'''
#Remove duplicates from a string.
'''
s='racecar'
output=[]
res=[]
for i in s:
    if i not in output:
        output.append(i)
print(''.join(output))
'''
'''
s='racecar'
output=set(s)
print(''.join(output))
'''
#Count frequency of each word in a string.
'''
s='venugopal is good learner and he doing is very bad'
output={}
word=s.split()
for i in word:
    output[i]=word.count(i)
print(output)
'''
#Find union, intersection, difference of two sets.
'''
s1={1,2,3,4,5}
s2={1,2,3,4,5,6,7,8}
print(s1|s2)
print(s2-s2)
print(s1&s2)
print(s1^s2)
res=s1.issubset(s2)
print(res)
res=s1.issuperset(s2)
print(res)
'''
#Count frequency of elements in a list using dictionary.
'''
x=[1,2,3,4,5,6,3,4,21,1,2]
output={}
for i in x:
    output[i]=x.count(i)
print(output)
'''
#Merge two dictionaries.
'''
x={'name':'venugopal','mobile':27621638}
y={'age':21,'section':2}
x.update(y)
print(x)
'''
#Find keys with maximum and minimum values in a dictionary.
'''
x={'a':1,'b':19,'c':3,'z':27,'y':22}
y=x.items()
print(max(x.values()))
'''
#6. Write a function to check prime number.
'''
def isprime(n):
    for i in range(2,n//2+1):
        if n%i==0:
            return False
        return True
res=isprime(8)
print(res)
'''
#Write a function to return factorial.
def isfact(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact
res=isfact(5)
print(res)






































