# Полиморфизм
# позволяет объектам разных классов иметь одинаковый метод(интерфейс) и
# при этом метод вести себя по разному в зависимости от класса

class Cat:
    def say(self):
        return 'мяу-мяу'

class Dog:
    def say(self):
        return 'гав-гав'

class Crow:
    def say(self):
        return 'кар-кар'

def animal_say(animal):
     return animal.say()

cat1=Cat()
dog1=Dog()
crow1=Crow()

print(animal_say(cat1))
print(animal_say(dog1))
print(animal_say(crow1))