class Class1:
    def __init__(self,value1):
        self.value1=value1
        self.value2=10

    def __getattr__(self, item):
        return f'Атрибут {item} не существует'
    # def __getattribute__(self, item):
        # return f'Получение атрибута {Item}'
    def __getattribute__(self, item):
        if item=='attr':
            return 'отсутсвует attr'
        else:
            return object.__getattribute__(self,item)

c1=Class1(11)
print(c1.value1)
print(c1.value2)
print(c1.v)
print(c1.attr)
print(c1.name)
#------------------------------------
class ClassR:
    def __init__(self,name):
        self.name=name

    def __getattr__(self, item):
        return f'Атрибут {item} не существует'
    # def __getattribute__(self, item):
        # return f'Получение атрибута {Item}'
    def __getattribute__(self, name):
        if name=='attr':
            return 'отсутсвует attr'
        else:
            return object.__getattribute__(self,name)

cr=ClassR('test')
print(cr.attr)
print(cr.some)
print(cr.name)
#---------------------
class Number:
    def __init__(self,value:int):
        self.value=value

    def __int__(self):
        return self.value

    def __index__(self):
        return self.value

n1=Number(10)
f=int(n1)
print(f)

#-----------------------------
class PersonI:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def __iter__(self):
        return iter([self.name,self.age])

ivan=PersonI('ivan20',20)
for param in ivan:
    print(param)

class Data:
    def __init__(self,lst):
        self.lsr=lst

    def __iter__(self):
        return iter(self.lsr)

    def __reversed__(self):
        return iter(self.lsr[::-1])

    def __len__(self):
        return len(self.lsr)

d=Data([1,2,3,4,5,6])
for i in  d:
    print(i)

print(list(reversed(d)))
l1=['один',"два","три","четыре","пять"]
d1=Data(l1)
for v in list(reversed(d1)):
    print(v)
print(len(d1))