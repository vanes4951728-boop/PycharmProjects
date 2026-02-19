products = 'яблоки, виноград, апельсины, томаты, огурец, капуста, хлеб белый, хлеб черный, чай'

all_products = products.split(', ')

fruits = all_products[0:3]
vegetables = all_products[3:6]
other = all_products[6:9]

original_list = ', '.join(all_products)

print(original_list)
print(fruits)
print(vegetables)
print(other)

print('\nСПИСОК ПОКУПОК ПО КАТЕГОРИЯМ:')

print('\nФрукты:')
for fruit in fruits:
    print(fruit)

print('\nОвощи:')
for vegetable in vegetables:
    print(vegetable)

print('\nДругие товары:')
for item in other:
    print(item)