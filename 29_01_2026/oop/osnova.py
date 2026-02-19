class Cat:
    breed='Мейкун'
    def kitten(self,*color):
        return f'Котята: {color}'
    def show_breed_info(self):
        return f'Порода: {self.breed}'

cat1=Cat()
print(cat1.kitten('Чёрный',"Белый","Рыжый"))

class Car:
    model='BMW'
    engine=1.8

    @staticmethod
    # декоратор статик метод позволяет сделать из метода функцию
    def drive():
        return 'RUN!!'

cat1=Car()
print(cat1.drive())
print(Car.drive())

print(cat1.__dict__)
print(Car.__dict__)
print(dir(Car))
print(dir(cat1))