#1). Write a generator to yield all substrings of a given string.?
#         Input: string = "abc"
#Output: a, ab, abc, b, bc, c
'''
s='abc'
def isstring(s):
    for ch in  s:
        yield ch
res=isstring(s)
for i in res:
    print(i)

x={'name':'venugopal','age':21,'marks':92}
x['grade']='A'
x['marks']=80
print(x)
del x['age']
print(x)

#keys
x={'name':'venugopal','age':21,'marks':92}
for i in x.keys():
    print(i)
    
#values
x={'name':'venugopal','age':21,'marks':92}
for i in x.values():
    print(i)

#keyvalues
x={'name':'venugopal','age':21,'marks':92}
for i in x.items():
    print(i)
#keys exits or not

x={'a':10,'b':20,'c':30}
key='c'
for i in x.keys():
    if key in i:
        print('key is exits')

    else:
        print('key is not exits')

#Word frequency count:
#Input: "hello world hello python"
#Output: {'hello': 2, 'world': 1, 'python': 1}

s="hello world hello python"
output={}
words=s.split()
for word in words:
   output[word]=words.count(word)
print(output)

d1 = {'a': 100, 'b': 200}
d2 = {'x': 300, 'y': 200}
res=d1.merge(d2)
print(res)

x={'a':100,'b':20,'c':30}
y=list(x.items())
for i in range(0,len(y)):
    for j in range(i+1,len(y)):
        if y[i][0]>y[j][0]:
            y[i],y[j]=y[j],y[i]
print(dict(y))

'''
d1 = {'a': 100, 'b': 200}
d2 = {'x': 300, 'y': 200}
res=d1|d2
print(res)















