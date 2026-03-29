'''
#1
#Write a Python function to find the smallest digit in a given number.
#input:Enter a number: 38249
#Output:2
def issmall(num):
    small=float('inf')
    for digit in str(num):
        d=int(digit)
        if d<small:
            small=d
    return small
res=issmall(38249)
print(res)

#2
#1.	Write a Python program that takes a string as input and generates a list where each element is a substrings.?
#Input: s = "Vcube"
#Output: ['v', 'vc', 'vcu', 'vcub', 'vcube']
s='Vcube'
def issubstring(st):
    output=[]
    word=''
    for ch in st:
        word=word+ch
        output.append(word)
    return output
res=issubstring('Vcube')
print(res)
print(issubstring('venu'))

#3
#3. Write a Python function to calculate the sum of even digits in a number.
#input:Enter a number: 123456
#Output:Sum of even digits: 12
def sumofeven(num):
    even_sum=0
    for digit in str(num):
        d=int(digit)
        if d%2==0:
            even_sum=even_sum+d
    return even_sum
res=sumofeven(123456)
print(res)

#4
#4. Write a Python function to count the number of words in a sentence.
#input:Python is a powerful language
#Output:5
s='Python is a powerful language'
def wordcount(st):
    result=st.split()
    word_count=0
    for i in result:
        word_count=word_count+1
    return word_count
res=wordcount(s)
print('word count is',res)
'''
#5. Write a Python function to check whether a number is a perfect number.
#Input:6     Divisors:-1,2,3(1+2+3=6)
#output:True
def isperfect(num):
    sum=0
    for i in range(1,num//2+1):
        if num%i==0:
            sum=sum+i
        if sum==num:
            return True
    return False
res=isperfect(496)
print(res)
print(isperfect(8128))
print(isperfect(33550336))

            

    





