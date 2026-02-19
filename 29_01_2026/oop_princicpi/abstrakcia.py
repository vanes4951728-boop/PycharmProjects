# Абстракция
# Абстрактный подход позволяет создавать интерфейсы и классы, которые определяют
# только те свойства и методы, которые необходимы для выполнения определенной задачи
# Позволяет создавать более гибкие и масштабируемые приложения

class Predator:
    def hunt(self):
        return 'Охотится'

class Car(Predator):
    def __init__(self,name,color):
        super().__init__()
        self.name=name
        self.color=color

    def name_info(self):
        return self.name
    def color_info(self):
        return self.color


cat1=Car('Mary',"Рыжая")
print(cat1.color_info())
print(cat1.name_info())
print(cat1.hunt())