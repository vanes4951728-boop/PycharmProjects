class Car:
    def __init__(self,color,engine,type_car,max_speed):
        self.color=color
        self.engine=engine
        self.type_car=type_car
        self.max_speed=max_speed

    def drive(self,boost):
        return f'Максимальная скорость:{self.max_speed},ускорение до 100:{boost}'

class Mercedes(Car):
    def __init__(self,color,engine,type_car,max_speed,model):
        super().__init__(color,engine,type_car,max_speed)
        self.model=model

    def model_mercedes(self):
        return f'Модель {self.model}'

mercedes_c300=Mercedes('чёрный',3.2,"кабриолет",300,"C")
print(mercedes_c300.drive(3))
print(mercedes_c300.model_mercedes())
