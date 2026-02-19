from random import choice

class Car:
    def __init__(self,model):
        self.model=model

    @staticmethod
    def drive(lst):
        eng=choice(lst)
        return eng

    def __repr__(self):
        return f'Car(model={self.model})'

print(Car.drive([1.2,1.8,3.5]))

car1=Car('Ford')
print(car1.drive([1.2,1.8,3.5]))
print(car1)