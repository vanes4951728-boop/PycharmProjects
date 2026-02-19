class Car:
    # метод конструктор
    def __init__(self,make,model,year):
        self.make=make
        self.model=model
        self.year=year
        self.odometer=0
    def drive(self,distance):
        self.odometer+=distance
        return f'Проехали дистанцию {distance} км. Итого пробег: {self.odometer} км'
    def get_car_info(self):
        return (f'Марка:{self.make}\nМодель:{self.model}\nГод:{self.year}.\n'
                f'Пробег:{self.odometer} км')



car1=Car('ГАЗ',2110,1990)
print(car1.get_car_info())
print("---------------------")
print(car1.drive(300))
print(car1.drive(600))
# print(car1.drive())
print(car1.drive(1000))
print(car1.get_car_info())
