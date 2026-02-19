from random import choice

class Pet:
    def __new__(cls):
        other=choice([Dog,Cat,Parrot])
        instance=super().__new__(other)
        print(f"Я {type(instance).__name__}")
        return instance

    def __init__(self):
        print("Pet не запускается")

class Dog:
    def say(self):
        print("гав-гав")

class Cat:
    def say(self):
        print("мяу-мяу")

class Parrot:
    def say(self):
        print("Кеша")

pet=Pet()
pet.say()

print(isinstance(pet,Pet))
print(isinstance(pet,Dog))
print(isinstance(pet,Cat))
print(isinstance(pet,Parrot))
