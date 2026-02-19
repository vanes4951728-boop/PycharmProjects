class Person:
    def __init__(self,name,age):
        self.__name=name
        self.__age=age

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self,age):
        if 0<age<100:
            self.__age=age
        else:
            print('Error! Недопустимое значение возраста')

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self,name):
        self.__name=name
    def __str__(self):
        return (f'Имя: {self.__name}\n'
                f'Возраст: {self.__age}')

person1=Person('Маша', 23)
print(person1)
person1.age=30
print(person1.age)
person1.name="Мария"
print(person1.name)
print(person1)