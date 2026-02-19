# магические методы-системные методы для работы с объектами
# __init__
# __dict__
# __new__
# __repr__
# __str__
# __add__
# __iter__
# __next__
# __del__
class HockeyPlayer:
    # документация
    """Класс хоккеист"""
    def __init__(self,name,surname):
        """метод инициализации"""
        self.name=name
        self.surname=surname
        self.goals=0
    def __str__(self):
        return (f'Имя - {self.name}\n'
                f'Фамилия - {self.surname}\n'
                f'Кол-во голов - {self.goals}')
    def __repr__(self):
        return f'HockeyPlayer{repr(self.name),repr(self.surname),repr(self.goals)}'
    def make_goal(self,count=1):
        """Метод подсчета голов"""
        self.goals+=count
    def analytics(self):
        return  f'Игрок: {self.name+' '+self.surname} забил {self.goals} голова'

# help(HockeyPlayer.analytics())
print(HockeyPlayer.__doc__)
ovechkin=HockeyPlayer('Александр',"Овечкин")
print(ovechkin)
print(repr(ovechkin))
print(ovechkin.__doc__)
print(ovechkin.make_goal.__doc__)
print(ovechkin.__init__.__doc__)

ovechkin.make_goal(10)
print(ovechkin)
print(ovechkin.analytics())
ovechkin.make_goal(6)
print(ovechkin.analytics())
ovechkin.make_goal(3)
print(ovechkin)
print(ovechkin.analytics())







