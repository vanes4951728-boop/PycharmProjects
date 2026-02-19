from  collections import OrderedDict
ordered=OrderedDict()

for i in range(10):
    ordered[i]=str(i)
for key in ordered:
    print(key, end=' ')
print()
print(ordered)
print(dict(ordered))

auto={"Company":"BMW","Model":"525","year":"2018",'engine':2.5}
try:
    print(auto['c'])
except KeyError as e:
    print('Error!',e)
import  collections
d=collections.defaultdict(str)
d['name']='Ivan'
print(d)
print(dict(d))
d['surname']
print(d)
print(dict(d))

s=collections.defaultdict(int)
l=[1,2,3,2,2,3,4,4,3,4,5]
for i in l:
    s[i]+=1
print(s)
s[0]
print(dict(s))
