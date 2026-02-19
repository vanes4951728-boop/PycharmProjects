class Building:
    def __init__(self,address,floor,flat):
        self.__address=address
        self.__floor=floor
        self.__flat=flat

    def get_address(self):
        return self.__address

    def get_floor(self):
        return self.__floor

    def set_floor(self,new_floor):
        self.__floor=new_floor

    def get_flat(self):
        return self.__flat

    def set_flat(self,new_flat):
        self.__flat=new_flat

    @staticmethod
    def create_building(address,floor,flat):
        return Building(address,floor,flat)

house=Building.create_building("ул. Липецкая",5,33)
print("Начальные значения:")
print("Адрес:",house.get_address())
print("Этаж:",house.get_floor())
print("Квартира:",house.get_flat())

house.set_floor(8)
house.set_flat(53)

print("\nЗначения после изменения:")
print("Этаж:",house.get_floor())
print("Квартира:",house.get_flat())