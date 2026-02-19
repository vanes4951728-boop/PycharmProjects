class ProductsList:
    def __init__(self):
        self.products=[]

    def add_products(self,product):
        self.products.append(product)
    def __len__(self):
        return len(self.products)

pl=ProductsList()
pl.add_products('Помидоры')
print(len(pl))
pl.add_products('Курица')
pl.add_products("Масло")
print(len(pl))