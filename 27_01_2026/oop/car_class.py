class Car:
    doors=5
    def car(self):
        pass
# объект/экземпляр
car=Car()


lst=[1,2,3]
print(isinstance(lst,list))
print(isinstance(car,Car))

# Что находится в классе
print(Car.__dict__)
# Что находится в экземпляре
print(Car().__dict__)
print(car.__dict__)

# Вызвать атрибут класса
print(Car().doors)
print(car.doors)
try:
    getattr(Car,"color")
except AttributeError as ae:
    print(ae)
# вывод значения атрибута класса
print(getattr(Car,'doors'))


# getattr(Car,"color",404)
print(getattr(Car,"color",404))
print(getattr(Car,"color","Атрибут не найден"))
#------------------------------------------------
# Задание атрибута класса
setattr(Car,'color','black')
print(getattr(Car,"color","Атрибут не найден"))

# print(car.color)
# print(Car().color)
#------------------------------------------------
# Удаление атрибута класса
delattr(Car,'color')
print(getattr(Car,"color","Атрибут не найден"))
#------------------------------------------------
# Задание атрибута экземляра класса
car_2=Car()
car_2.engine=2.5
print(car_2.engine)
print(getattr(car_2,"engine","атрибут мотор не задан"))
#--------------------------------------------------
print(car_2.__dict__)
#-------------------------------------------------
class NewCar:
    model='BMW'
    def drive(self):
        print('START.....')
# NewCar.drive() Error
print(getattr(NewCar,'drive'))
print(NewCar.drive)

print(NewCar()) # Объект
print(NewCar) #Класс

print(type(NewCar()))
# print(type(NewCar.drive))
# print(type(NewCar().drive()))
#----------------------------------------------

new_car1=NewCar()
new_car1.drive()
print(new_car1.model)

