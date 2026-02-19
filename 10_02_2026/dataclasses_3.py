from dataclasses import dataclass, field


@dataclass
class Person:
    first_name: str = "Ivan"
    last_name: str = "Ivanov"
    age: int = 30
    job: str = "Python Developer"

l1=[('Mary','Frolova',23,'QA Engineer'),
    ('Julia','Anderson',25,"C# Developer"),
    ('Anna',"Borisova",22,'Python Developer')]

classes=[]
for i in l1:
    x=Person(i[0],i[1],i[2],i[3])
    classes.append(x)
print(classes)
for p in classes:
    print(p)
    print(p.last_name)

#-------------------------------
@dataclass(order=True)
class Person1:
    first_name: str = "Ivan"
    last_name: str = "Ivanov"
    age: int = 30
    job: str = "Python Developer"
    sort_str:str=field(init=False,repr=False)
    def __post_init__(self):
        self.sort_str=self.first_name

p1=Person('Mary','Frolova',23,'QA Engineer')
p2=Person1('Julia','Anderson',25," Developer")
p3=Person1('Mary','Frolova',24,'QA Engineer')
print(p1==p2)
print(p1)
print(p2)
print(p1==p3)
p4=Person1(first_name='One')
p5=Person1(first_name='One')
print(p4==p5)


#-------------------------------
@dataclass(eq=False)
class BaseEmployee:
    first_name: str = "Ivan"
    last_name: str = "Ivanov"
    age: int = 30
    job: str = "Python Developer"

    def __eq__(self, other):
        return self.first_name==other.first_name
be1=BaseEmployee('Mary','Frolova',23,'QA Engineer')
be2=BaseEmployee('Mary','Antonova',25,'Python Developer')
be3=BaseEmployee('Mary','Frolova',24,'QA Engineer')

print(be1==be2)
print(be1==be3)