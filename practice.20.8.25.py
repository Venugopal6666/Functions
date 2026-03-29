'''
#1
#1.Write a Python program to print only the vowels from a given string?
#input: ’Programming is fun’
#output: ’o a i i u’
s='Programming is fun'
def vowels(st):
    vowel='AEIOUaeiou'
    output=[]
    for ch in st:
        if ch in vowel:
            output.append(ch)
    result=' '.join(output)
    return f"'{result}'"
res=vowels(s)
print(res)

#2
#2.Write a Python program to print only the consonants from a given string?
#input: ’Python is cool’
#output: ‘P y t h n s c l’
s='Python is cool'
def consonants(st):
    vowels='AEIOUaeiou'
    output=[]
    for ch in st:
        if ch not in vowels:
            output.append(ch)
    result=' '.join(output)
    return f"'{result}'"
res=consonants(s)
print(res)

#3
#3.Write a Python program to count how many vowels are in a given string?
#input: ’Education is important’
#output: 9
s='Education is important'
def vowelcount(st):
    vowel='AEIOUaeiou'
    count=0
    for ch in st:
        if ch in vowel:
            count=count+1
    return count
res=vowelcount(s)
print(res)

#4
#4.Write a Python program to reverse a given string?
#input: Python
#output: nohtyP
s='Python'
def reverse(st):
    output=''
    for ch in st:
        output=ch+output
    return output
res=reverse(s)
print(res)
'''
#5
#5. Write a Python program to check which numbers in a
#given list of integers are palindromes.
#           Input: [121, 123, 454, 789, 989]
#          Output: [121, 454, 989]
x=[121, 123, 454, 789, 989]
def ispalindrome(l):
    output=[]
    for i in range(len(l)):
        if str(x[i])==str(x[i])[::-1]:
            output.append(x[i])
    return output
res=ispalindrome([121,123,454,789,989])
print(res)




























