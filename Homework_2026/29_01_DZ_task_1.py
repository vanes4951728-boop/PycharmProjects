class Devise:
    def __init__(self,name,price,brand,warranty):
        self.name=name
        self.price=price
        self.brand=brand
        self.warranty=warranty

    def show_info(self):
        print(f"Название: {self.name}")
        print(f'Бренд: {self.brand}')
        print(f'Цена: {self.price} руб')
        print(f'Гарантия: {self.warranty} месяцев')

class Phone(Devise):
    def __init__(self,name,price,brand,warranty,ram,storage):
        super().__init__(name,price,brand,warranty)
        self.ram=ram
        self.storage=storage

    def show_info(self):
        super().show_info()
        print(f'Оперативная память: {self.ram} GB')
        print(f"Встроенная память: {self.storage} GB")

phone=Phone(
    name="Iphone 16",
    price=79990,
    brand="Apple",
    warranty=12,
    ram=8,
    storage=256

)
phone.show_info()
print('----------------------------------')

class Devise:
    def __init__(self,name,price,brand,warranty):
        self.name=name
        self.price=price
        self.brand=brand
        self.warranty=warranty

    def show_info(self):
        print(f'Название: {self.name}')
        print(f'Бренд: {self.brand}')
        print(f'Цена: {self.price} руб')
        print(f'Гарантия: {self.warranty}')

class Blender(Devise):
    def __init__(self,name,price,brand,warranty,power,capacity,speed_levels,material):
        super().__init__(name,price,brand,warranty)
        self.power=power
        self.capacity=capacity
        self.speed_levels=speed_levels
        self.material=material

    def show_info(self):
        super().show_info()
        print(f"Мощность: {self.power} Вт")
        print(f'Объём чаши: {self.capacity} л')
        print(f'Колличество скоростей: {self.speed_levels}')
        print(f'Материал корпуса: {self.material}')

blender=Blender(
    name="Блендер Kitfort 878",
    price="5990",
    brand="Kitfort",
    warranty="24",
    power=1500,
    capacity="2.0",
    speed_levels="20",
    material="нержавеющая сталь"
)

blender.show_info()
print('-------------------------------------')


class Devise:
    def __init__(self,name,price,brand,warranty):
        self.name=name
        self.price=price
        self.brand=brand
        self.warranty=warranty

    def show_info(self):
        print(f'Название: {self.name}')
        print(f"Бренд: {self.brand}")
        print(f'Цена {self.price} руб')
        print(f'Гарантия: {self.warranty} месяцев')


class MeatGrinder(Devise):
    def __init__(self,name,price,brand,warranty,power,capacity,speed,attachments):
        super().__init__(name,price,brand,warranty)
        self.power=power
        self.capacity=capacity
        self.speed=speed
        self.attachments=attachments

    def show_info(self):
        super().show_info()
        print(f'Мощность: {self.power} Вт')
        print(f'Объём загрузочного лотка: {self.capacity} мл')
        print(f'Скорость вращения: {self.speed} об/мин')
        print(f'Насадки: {','.join(self.attachments)}')

meat_grinder=MeatGrinder(
    name='Мясорубка Philips PMC',
    price=19990,
    brand='Philips',
    warranty=12,
    power=2500,
    capacity=500,
    speed=250,
    attachments=["решетка крупная","решетка мелкая","решетка для фарша"]
)

meat_grinder.show_info()
print("----------------------------------------------------------")