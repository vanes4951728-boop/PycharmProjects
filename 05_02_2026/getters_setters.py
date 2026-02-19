# геттеры(получатели)-методы,исользуемые для доступа к частным атрибутам
# сеттеры(установщик)-методы, используемые для установки значений частных атрибутов

class Person:
    def __init__(self,name,age):
        self.__name=name
        self.__age=age

    def print_info(self):
        print(f'Имя: {self.__name}')
        print(f'Возраст: {self.__age}')

# Ivan=Person('Ivan',40)
# Ivan.print_info()
# Ivan._Person__name='Иван'
# Ivan.print_info()
#--------------------------------------------------

class PersonOne:
    def __init__(self,name,age):
        self.__name=name
        self.__age=age
    # сеттер
    def set_age(self,age):
        if 0<age<100:
            self.__age=age
        else:
            print('Недопустимое значение возраста')
    # функция
    @staticmethod
    def is_adult(age):
        if age>=18:
            return True
        else:
            return False

    # геттеры
    def get_age(self):
        return  self.__age
    def get_name(self):
        return self.__name

    def print_info(self):
        print(f'Имя: {self.__name}')
        print(f'Возраст: {self.__age}')


ivan=PersonOne('Ivan',40)
ivan.print_info()
# вызов сеттера
ivan.set_age(45)
# вызов геттеров
print(ivan.get_age())
print(ivan.get_name())
ivan.print_info()
print(PersonOne.is_adult(40))