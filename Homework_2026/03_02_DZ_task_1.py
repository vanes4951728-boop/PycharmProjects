class Airplane:
    def __init__(self, model: str, max_passengers: int, current_passengers: int = 0):
        """
        Инициализация самолета
        :param model: модель самолета
        :param max_passengers: максимальное количество пассажиров
        :param current_passengers: текущее количество пассажиров
        """
        self.model = model
        self.max_passengers = max_passengers
        self.current_passengers = current_passengers

    def __eq__(self, other):
        """
        Проверка на равенство типов самолетов
        """
        if not isinstance(other, Airplane):
            return NotImplemented
        return self.model == other.model

    def __gt__(self, other):
        """
        Сравнение по максимальному количеству пассажиров (>)
        """
        if not isinstance(other, Airplane):
            return NotImplemented
        return self.max_passengers > other.max_passengers

    def __lt__(self, other):
        """
        Сравнение по максимальному количеству пассажиров (<)
        """
        if not isinstance(other, Airplane):
            return NotImplemented
        return self.max_passengers < other.max_passengers

    def __ge__(self, other):
        """
        Сравнение по максимальному количеству пассажиров (>=)
        """
        if not isinstance(other, Airplane):
            return NotImplemented
        return self.max_passengers >= other.max_passengers

    def __le__(self, other):
        """
        Сравнение по максимальному количеству пассажиров (<=)
        """
        if not isinstance(other, Airplane):
            return NotImplemented
        return self.max_passengers <= other.max_passengers

    def __add__(self, passengers: int):
        """
        Увеличение количества пассажиров
        """
        new_count = self.current_passengers + passengers
        if new_count > self.max_passengers:
            raise ValueError("Превышено максимальное количество пассажиров")
        return Airplane(self.model, self.max_passengers, new_count)

    def __sub__(self, passengers: int):
        """
        Уменьшение количества пассажиров
        """
        new_count = self.current_passengers - passengers
        if new_count < 0:
            raise ValueError("Количество пассажиров не может быть отрицательным")
        return Airplane(self.model, self.max_passengers, new_count)

    def __iadd__(self, passengers: int):
        """
        Увеличение количества пассажиров (+= )
        """
        new_count = self.current_passengers + passengers
        if new_count > self.max_passengers:
            raise ValueError("Превышено максимальное количество пассажиров")
        self.current_passengers = new_count
        return self

    def __isub__(self, passengers: int):
        """
        Уменьшение количества пассажиров (-= )
        """
        new_count = self.current_passengers - passengers
        if new_count < 0:
            raise ValueError("Количество пассажиров не может быть отрицательным")
        self.current_passengers = new_count
        return self

    def __str__(self):
        return (f"Самолет {self.model}: "
                f"макс. пассажиров: {self.max_passengers}, "
                f"текущих пассажиров: {self.current_passengers}")

if __name__ == "__main__":
    boeing = Airplane("Boeing 737", 189, 100)
    airbus = Airplane("Airbus A320", 180, 90)
    print(boeing == airbus)

    print(boeing > airbus)
    print(boeing < airbus)

    boeing += 50
    print(boeing)

    boeing -= 30
    print(boeing)


