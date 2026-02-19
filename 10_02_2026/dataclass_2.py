from dataclasses import dataclass

# @dataclass
# class Person:
#     first_name:str
#     last_name:str
#     age:int
#     job:str
#

@dataclass
class Person:
    first_name:str = "Ivan"
    last_name:str = "Ivanov"
    age:int = 30
    job:str = "Python Developer"

person_one=Person()
print(person_one)

@dataclass
class Person1:
    first_name: str = "Ivan"
    last_name: str = "Ivanov"
    age: int = 30
    job: str = "Python Developer"

    def __repr__(self):
        return (f"FirstName: {self.first_name}\n"
                f"LastName: {self.last_name}\n"
                f"Age: {self.age}\n"
                f"Job: {self.job}")

person_two=Person1()
print(person_two)

from dataclasses import astuple,asdict

person_three=Person1()
print(astuple(person_three))
print(asdict(person_three))

from pprint import pprint
pprint(asdict(person_three))

print('-------------------------------')

@dataclass(frozen=True)
class Person2:
    first_name: str = "Ivan"
    last_name: str = "Ivanov"
    age: int = 30
    job: str = "Python Developer"

p2=Person2()
# p2.age=31
pprint(asdict(p2))

@dataclass
class Person3:
    first_name: str = "Ivan"
    last_name: str = "Ivanov"
    age: int = 30
    job: str = "Python Developer"

p3=Person3()
p3.job='Senior Python Developer'
pprint(asdict(p3))

#----------------------------------------------------
class PersonZero:
    def __init__(self,first_name,last_name,age,job):
        self.first_name=first_name
        self.last_name=last_name
        self.age=age
        self.job=job

    def __eq__(self, other):
        if other.__class__ is not self.__class__:
            return NotImplemented
        return (self.first_name,self.last_name,self.age,
                self.job)== (other.first_name,other.last_name,other.age,other.job)

first_person=PersonZero('Ivan','Ivanov','30','Python Developer')
second_person=PersonZero('Ivan','Ivanov',30,"Python Developer")

print(first_person==second_person)

p4=Person3('Julia','Anderson',23,'QA Engineer')
p5=Person3('Julia','Anderson',23,'QA Engineer')
print(p4==p5)

from dataclasses import field

@dataclass
class PersonF:
    first_name: str = "Ivan"
    last_name: str = "Ivanov"
    age: int = 30
    job: str = "Python Developer"
    full_name:str = field(init=False,repr=False)

p1f=PersonF()
print(p1f)

@dataclass
class PersonF:
    first_name: str = "Ivan"
    last_name: str = "Ivanov"
    age: int = 30
    job: str = "Python Developer"
    full_name:str = field(init=False,repr=True)
    def __post_init__(self):
        self.full_name=self.first_name+' '+self.last_name

p1f=PersonF()
print(p1f)

p2f=PersonF('Julia','Anderson',23,'QA Engineer')
print(p2f)

print(p2f.full_name)

# -------------------
print('--------------')

@dataclass(order=True)
class PersonOrder:
    first_name: str = "Ivan"
    last_name: str = "Ivanov"
    age: int = 30
    job: str = "Python Developer"
    sort_index:int=field(init=False,repr=False)
    def __post_init__(self):
        self.sort_index=self.age

po1=PersonOrder(age=35)
po2=PersonOrder(age=41)
print(po1)
print(po2)
print(po1<po2)