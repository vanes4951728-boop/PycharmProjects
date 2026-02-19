class Person:
    def __init__(self,name,age):
        self.__name=name
        self.__age=age

    def __str__(self):
        return (f'Имя: {self.__name}\n'
                f'Возраст: {self.__age}')
    def __repr__(self):
        return f'Person(name={self.__name},age={self.__age}'

masha=Person('Mary',19)
print(masha)
print(repr(masha))
#--------------------------
from dataclasses import dataclass

@dataclass
class PersonData:
    name:str
    surname:str
    hair_color:str
    age:int

student=PersonData("Mary","Ivanova","blonde",22)
print(student)