#functions
#1).Write a Python function to find the product of all digits in a number.
#Input:Enter a number: 123
#output: Product of digits is 6
'''
def isproduct(n):
    product=1
    while n>0:
        result=n%10
        product=product*result
        n=n//10
    return product
res=isproduct(12345)
print('product of digits is',res)
'''
#3).Write a Python function to calculate the sum of even digits in a number.
#input: Enter a number: 123456
#Output: Sum of even digits: 12
'''
def isevensum(n):
    even_sum=0
    while n>0:
        remainder=n%10
        if remainder%2==0:
            even_sum=even_sum+remainder
        n=n//10
    return even_sum
res=isevensum(123456)
print('sum of even digits is',res)
'''
#4).Write a Python function to count the number of factors of a given number.
#Input:Enter a number: 12
#output: Number of factors of 12 is 6
'''
def isfactor(n):
    count=0
    for i in range(1,n+1):
        if n%i==0:
            count=count+1
    return count
res=isfactor(12)
print('number of factors of 12 is',res)
'''
#5).Write a Python function to count the number of vowels and consonants in a string.
#input: Enter a string: Hello World
#output: Vowels: 3  
#Consonants: 7
'''
string='Hello World'
def isvowelcount(string):
    vowels='AEIOUaeiou'
    c_count=0
    v_count=0
    for i in string:
        if i in vowels:
            v_count=v_count+1
            
        if i not in vowels and i!=" " and i not in"!@#$%^&*()_+{}:?":
            c_count=c_count+1
    return c_count ,v_count

res=isvowelcount(string)
print("consonants->",res[0])
print("vowels->",res[1])
'''
#2).Write a Python function to check number is an Armstrong number.
#input: Enter a number: 153
#output:153 is an Armstrong number.
















        
