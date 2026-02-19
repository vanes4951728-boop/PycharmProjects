# написать класс Zebra, у которого есть метод поочередно выводящий цвет зебры

class Zebra:
    color=True
    def change_color(self):
        if self.color:
            print('Белая')
        else:
            print('Чёрная')
        self.color=not self.color

zebra=Zebra()
zebra.change_color()
zebra.change_color()
zebra.change_color()
zebra.change_color()
zebra.change_color()
zebra.change_color()
zebra.change_color()
zebra.change_color()
zebra.change_color()
zebra.change_color()