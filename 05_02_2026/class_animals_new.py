class Animal:
    def __new__(cls,animal, *args, **kwargs):
        if cls is Animal:
            if animal=='cat':
                return super().__new__(Cat)
            elif animal=='crow':
                return super().__new__(Crow)
            else:
                return super().__new__(cls)
        return super().__new__(cls)

class Cat(Animal):
    def cat_say(self):
        print('Мяу-мяу')

class Crow(Animal):
    def crow_say(self):
        print('Кар-кар')

cat=Animal('cat')
crow=Animal('crow')
dog=Animal('dog')
cat.cat_say()
crow.crow_say()
print(isinstance(cat,Animal))
print(isinstance(cat,Cat))
print(isinstance(dog,Animal))
print(isinstance(dog,Cat))