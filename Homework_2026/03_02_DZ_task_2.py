class Flat:
    def __init__(self, area: float, price: float):
        """
        Инициализация объекта квартиры
        :param area: площадь квартиры в квадратных метрах
        :param price: стоимость квартиры
        """
        self.area = area
        self.price = price

    def __eq__(self, other) -> bool:
        """Перегрузка оператора == для сравнения площадей"""
        if not isinstance(other, Flat):
            return NotImplemented
        return self.area == other.area

    def __ne__(self, other) -> bool:
        """Перегрузка оператора != для сравнения площадей"""
        if not isinstance(other, Flat):
            return NotImplemented
        return self.area != other.area

    def __lt__(self, other) -> bool:
        """Перегрузка оператора < для сравнения цен"""
        if not isinstance(other, Flat):
            return NotImplemented
        return self.price < other.price

    def __le__(self, other) -> bool:
        """Перегрузка оператора <= для сравнения цен"""
        if not isinstance(other, Flat):
            return NotImplemented
        return self.price <= other.price

    def __gt__(self, other) -> bool:
        """Перегрузка оператора > для сравнения цен"""
        if not isinstance(other, Flat):
            return NotImplemented
        return self.price > other.price

    def __ge__(self, other) -> bool:
        """Перегрузка оператора >= для сравнения цен"""
        if not isinstance(other, Flat):
            return NotImplemented
        return self.price >= other.price

    def __str__(self):
        """Строковое представление объекта"""
        return f"Квартира: площадь={self.area}м², цена={self.price} руб."

flat1 = Flat(50, 5000000)
flat2 = Flat(50, 4500000)
flat3 = Flat(60, 5000000)

print(flat1 == flat2)
print(flat1 != flat3)
print(flat1 > flat2)
print(flat1 <= flat3)

