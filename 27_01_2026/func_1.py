


def return_name(name):
    return f'Привет,{name}'

def print_name(name):
    print(f'Привет, {name}')

def demo(x,y):
    for i in range(x):
        yield y

generator=demo(11,'Generator')
print(generator)

for i in range(11):
    print(next(generator))

# for i in range(12): Error
#     print(next(generator))

def s_gen():
    yield 1
    yield 2
    yield 3
    yield 4

gen=s_gen()
print(gen)
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
# print(next(gen)) Error
print('------------------------------------------')

def read_file(file_path):
    with open(file_path,'r',encoding='utf-8') as f:
        for l in f:
            yield l.strip()
# print(next(read_file('file1.txt')))
for line in read_file('file1.txt'):
    print(line)

#-----------------------------------------------------------------

def numbers_prime(l):
    number=2
    while number<l:
        if all(number%i!=0 for i in range(2,int(number**0.5)+1)):
            yield number
        number+=1
for number_prime in numbers_prime(30):
    print(number_prime)
#---------------------------------------------------------
lst1=[True,True,True,True]
print(all(lst1))
lst2=['Миша',"Лиза","Катя","Маша",""]
print(all(lst2))
lst3=['Миша',"Лиза","Катя","Маша",0]
print(all(lst3))
lst4=[1,2,3,4,5,6]
print(all(i>0 for i in lst4))
print(all(i>2 for i in lst4))
#-----------------------------------------------------------
# any()
lst5=[False,False,False,False,False,True]
print(any(lst5))
lst6=['Миша',"Лиза","Катя","Маша",False]
lst7=[]
print(any(lst7))
lst8=['','']
print(any(lst8))
print(any([0,0,0,0,0,0,0]))
print(any([0,0,0,0,0,0,1]))
lst9=[1,2,3,4,5,6]
print(any(i>2 for i in lst9))
# ------------------------------------
# next()
lst10=[1,2,3,4,5,6]
# for i in lst10:
#     print(i)
x=iter(lst10)
print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))
# print(next(x))
lst11=['Миша',"Лиза","Катя","Маша",False]

# name=iter(lst11)
# print(next(name))
# for i in range(len(lst11)):
#     print(next(name))
# ---------------
# enumerate()
for index,value in enumerate(lst11,start=2):
    print(index,value)