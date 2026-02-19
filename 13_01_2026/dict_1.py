auto={"Company":"BMW","Model":"525","year":"2018",'engine':2.5}

if 'Company' in auto:
    print(True)

if '525' in auto:
    print(True)
elif '525' not in auto:
    print(False)

if 'BMW' in auto.values():
    print(True)
else:
    print(False)
# ------------------------------------------
print('----------------')
my_dict={}
print(type(my_dict))

my_dict[1]='Hello'
print(my_dict)

my_dict['hello']='world'
print(my_dict)

my_numbers=[1,2,3,4,5]
my_products=['огурцы',"бройлер","масло сливочное","молоко","макароны"]


# print(type(list_zip_products))
list_zip_products=zip(my_numbers,my_products)
products_list=list(list_zip_products)
list_zip_products=zip(my_numbers,my_products)
products=dict(list_zip_products)


print(f'Словарь: {products}')
print(f'Список кортежей: {products_list}')

for k,v in products.items():
    print(f'{k}) {v}')

print('----------------')
products_info={1: {'огурцы':199}, 2: {'бройлер':200}, 3: {'масло сливочное':108}, 4: {'молоко':95}, 5: {'макароны':79}}
for k,v in products_info.items():
    for product,price in v.items():
        print(f'{k}) {product} : {price} руб.')

# --------------
numbers_list=[1,2,3,4,5]
product_list=['огурцы',"бройлер","масло сливочное","молоко","макароны"]
price_list=[199,200,108,95,79]

pp=list(zip(product_list,price_list))
# print(pp)
npp=dict(zip(numbers_list,pp))
# print(npp)
for k,v in npp.items():
    print(f'{k}) {v[0]} : {v[1]} руб.')
# ---------------------
print(my_dict)
my_dict[2]='thing'
print(my_dict)
print(products_list)
my_dict.update(products_list)
print(my_dict)

