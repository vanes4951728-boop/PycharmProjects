class Person:
    def __new__(cls, name,surname,age):
        print(f"__new__ вызывается с {name},{surname},{age}")
        if age<0 or age>100000:
            print('Невозможно создать объект класса Person не входящий в промежуток')
            return None
        instance=super().__new__(cls)
        return instance
    def __init__(self,name,surname,age):
        print(f'__init__ вызывается с {name},{surname},{age}')
        self.name=name
        self.surname=surname
        self.age=age

person_one=Person('Иван',"Иванов",30)
person_two=Person("Тразин","Неисчислимый",-6000000)