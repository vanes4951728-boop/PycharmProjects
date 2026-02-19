class Car:
    def __init__(self,model,color,age,odometer):
        self.model=model
        self.color=color
        self.age=age
        self.odometer=odometer

    # def __str__(self):
    def model_info(self):
        return (f'Модель:{self.model}\nЦвет:{self.color}\n'
                f'Возраст:{self.age}\nПробег:{self.odometer}')

    def drive(self,distance):
        self.odometer+=distance
        return self.odometer

    def car_age(self,new_age):
        self.age+=new_age
        return self.age


class RentCar(Car):
    def __init__(self,model,color,age,odometer,driver_name,purpose,rent_time,fixing=False):
        super().__init__(model,color,age,odometer)
        self.driver_name=driver_name
        self.purpose=purpose
        self.fixing=fixing
        self.rent_time=rent_time

    def full_info(self):
        return (f'Модель:{self.model}\nЦвет:{self.color}\n'
                f'Возраст:{self.age}\nПробег:{self.odometer}\n'
                f'Арендатор:{self.driver_name}\nЦель аренд:{self.purpose}\n'
                f'Аренда на: {self.rent_time} лет')
    def  fix_info(self,fix):
        if fix:
            self.fixing=fix
            return f'Повреждения:{self.fixing}'
        else:
            return 'Повреждений нет'

car1=Car('Ford Transit','белый',2,5000)
print(car1.model_info())
car2=RentCar('Ford Transit','белый',2,5000,'Василий',"Грузоперевозка",3)
# print(RentCar.__dict__)
print()
print(car2.model_info())
print()
print(car2.full_info())
print()
car2.drive(2000)
car2.car_age(1)
print(car2.full_info())
print(car2.fix_info('Лобовое стекло побито градом'))