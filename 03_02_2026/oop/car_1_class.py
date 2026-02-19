class Pencil:
    def __init__(self,color='серый'):
        self.color=color
    def draw_picture(self):
        return f'Нарисован рисунок цветом:{self.color}'

# def foo(x=1):
#     return x
# print(foo(6))
# print(foo())
pencil_1=Pencil()
pencil_2=Pencil('красный')
# print(pencil_1.draw_picture())
# print(pencil_2.draw_picture())


class Car:
    def __init__(self,color,consumption,tank_volume,miles=0):
        self.color=color
        self.consumption=consumption
        self.tank_volume=tank_volume
        self.reverse=tank_volume
        self.miles=miles
        self.engine_is_on=False

    def __str__(self):
        return (f'Цвет - {self.color}\n'
                f'Расход топлива - {self.consumption}\nОстаток бака - {self.reverse}\n'
                f'Пробег - {self.miles}')
    # def get_info(self):
    #     return (f'Цвет - {self.color}\n'
    #             f'Расход топлива - {self.consumption}\nОстаток бака - {self.reverse}\n'
    #             f'Пробег - {self.miles}')

    def start_engine(self):
        if self.engine_is_on:
            return f'Двигатель уже запущен'
        elif self.reverse==0:
            return  f'Бак пуст'
        else:
            self.engine_is_on=True
            return f'Двигатель запущен'
    def stop_engine(self):
        if self.engine_is_on or self.reverse==0:
            return f'Двигатель выключен'
        else:
            return  f'Двигатель уже выключен'
    def drive(self,distance):
        if not self.engine_is_on:
            return 'Двигатель выключен'
        elif self.reverse/self.consumption*100<distance:
            return 'Низкий уровень топлива'
        elif self.reverse==0:
            self.stop_engine()
        else:
            self.miles+=distance
            self.reverse-=distance/100*self.consumption
            return (f'Полный путь - {self.miles} км\n'
                    f'Остаток топлива - {self.reverse} л\n'
                    f'{self.reverse/self.tank_volume*100:.1f}%')
car1=Car(color='красный',consumption=10,tank_volume=60)
print(car1)
# print(car1.get_info())
# print(car1.color)
# print(car1.stop_engine())
# print(car1.drive(80))
print('-----')
print(car1.start_engine())
print('-----')
print(car1.drive(80))
print('---')
print(car1.drive(160))
print('---')
print(car1.drive(60))
print('----')
print(car1)
print('-')
print(car1.drive(300))
print('-')
print(car1)
print('-')
print(car1.drive(20))
print('-')
print(car1.stop_engine())