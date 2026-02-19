class Person:
    def __init__(self,name,age):
        self.__name=name
        self.__age=age

    def __str__(self):
        return f'Имя: {self.__name}\nВозраст: {self.__age}'
    def __repr__(self):
        return f'Person(name="{self.__name}", age="{self.__age}"'

masha=Person('Mary',19)
print(masha)

print(repr(masha))

from dataclasses import dataclass

@dataclass
class PersonData:
    name:str
    age:int

julia=PersonData('Julia',30)
print(julia)
print(f'Имя: {julia.name}\nВозраст: {julia.age}')

# --------------------
class PersonNew:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def __repr__(self):
        return f'PersonNew(name="{self.name}", age="{self.age}")'
    def __eq__(self, other):
        if other.__class__ is self.__class__:
            return (self.name,self.age)==(other.name,other.age)
        return NotImplemented

@dataclass
class PersonNewData:
    name:str
    age:int

nick=PersonNew('Nick',40)
boris=PersonNew('Boris',30)
boris2=PersonNew('Boris',30)
peter=PersonNew('Peter',30)


print(boris==boris2)
print(boris==peter)
print(boris2==nick)
print(boris)
# ----------------
julia1=PersonNewData('Julia',30)
ivan1=PersonNewData('Ivan',30)
olga1=PersonNewData('Olga',40)
olga2=PersonNewData('Olga',40)

print(olga1==olga2)
print(olga1==julia1)
print(ivan1==julia1)
print(olga1)