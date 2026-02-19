class Ship:
    def __init__(self,name,country,year):
        self.name=name
        self.county=country
        self.year=year

    def show_info(self):
        print(f'Корабль: {self.name}')
        print(f'Страна: {self.county}')
        print(f'Год постройки: {self.year}')

class Frigate(Ship):
    def __init__(self,name,country,year,weapon_count):
        Ship.__init__(self,name,country, year)
        self.weapon_count=weapon_count

    def show_info(self):
        Ship.show_info(self)
        print(f'Количесто орудий: {self.weapon_count}')

my_frigate=Frigate(
    name="Александр Невский",
    country="Россия",
    year=2025,
    weapon_count=14
)

my_frigate.show_info()
print('---------------------------------')

class Ship:
    def __init__(self,name,country,year):
        self.name=name
        self.country=country
        self.year=year

    def show_info(self):
        print(f'Корабль: {self.name}')
        print(f'Страна: {self.country}')
        print(f'Год постройки: {self.year}')

    def move(self):
        print(f'{self.name} начинает движение')

    def stop(self):
        print(f'{self.name} останавливается')

class Destroyer(Ship):
    def __init__(self,name,country,year,guns,torpedoes):
        Ship.__init__(self,name,country,year)
        self.guns=guns
        self.torpedoes=torpedoes

    def show_info(self):
        Ship.show_info(self)
        print(f'Количество орудий: {self.guns}')
        print(f'Количество торпед: {self.torpedoes}')

    def fire_guns(self):
        print(f'{self.name} Ведет артиллерийский огонь')

    def launch_torpedoes(self):
        print(f'{self.name} запускает торпеды')

class Cruiser(Ship):
    def __init__(self, name, country, year, missiles, aircraft):
        Ship.__init__(self,name,country,year)
        self.missiles=missiles
        self.aircraft=aircraft

    def show_info(self):
        Ship.show_info(self)
        print(f'Количество ракет: {self.missiles}')
        print(f'Количество самолётов: {self.aircraft}')

    def launch_missiles(self):
        print(f'{self.name} производит ракетный залп')

    def launch_aircraft(self):
        print(f'{self.name} запускает авиагруппу')

destroyer=Destroyer(
    name="Сомали",
    country="Мали",
    year=2014,
    guns=2,
    torpedoes=10
)

print("Информация об эсминце:")
destroyer.show_info()
destroyer.move()
destroyer.fire_guns()
destroyer.launch_torpedoes()
destroyer.stop()
print('-------------------------')

cruiser=Cruiser(
    name='Булгария',
    country='Россия',
    year=1989,
    missiles=64,
    aircraft=2
)

print('Информация о крейсере:')
cruiser.show_info()
cruiser.move()
cruiser.launch_missiles()
cruiser.launch_aircraft()
cruiser.stop()