class Cat:
    def __init__(self,breed,color,age):
        self.breed=breed
        self.color=color
        self.age=age

    def cat_say(self):
        return f"{self.breed} say: Мяу"
    def sleep(self):
        return f"Любит спать,ее цвет:{self.color},возраст:{self.age}"

cat1=Cat('Сибирская порода',"Пепельная",2)
print(cat1.breed)
print(cat1.color)
print(cat1.age)

print(cat1.cat_say())
print(cat1.sleep())
class HomeCat(Cat):
    def __init__(self,breed,color,age,name,owner):
        super().__init__(breed,color,age)
        self.name=name
        self.owner=owner

    def name_cat(self):
        return f"Кличка: {self.name}"
    def cat_owner(self):
        return f"Владелец: {self.owner}"

    def new_age(self):
        self.age+=1
        return self.age
    def cat_info(self):
        return (f'Порода:{self.breed}\nЦвет:{self.color}\n'
                f'Кличка:{self.name}\nВозраст {self.age}\nХозяин:{self.owner}')
cat2=Cat('Мейкун',"Чёрно-белый",3)
print(cat2.cat_say())
print(cat2.sleep())

cat3=HomeCat('Мейкун',"Чёрно-белый",3,"Василиса","Юлия")
print(cat3.owner)
print(cat3.name)
print(cat3.cat_info())
#-------------------------------
print(cat3.sleep())
print(cat3.cat_say())
print(cat3.cat_owner())
print(cat3.name_cat())
cat3.new_age()
print(cat3.cat_info())