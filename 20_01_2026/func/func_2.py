def func_name(param1,param2):
    pass

print('hello')

#Процедура
def hello(name):
    print('Привет,'+name)

names=['Вова', "Маша","Саша","Анна","Наташа"]
for n in names:
    hello(n)
def hello_r(name):
    return f'Привет,{name}'
print()
for n in names:
    privet=hello_r(n)
    print(privet)
#------------------------------------------------
def sum_a_plus_b(a,b):
    s=a+b
    return s
def sum_a_plus_b_print(a,b):
    print(a+b)

number1=sum_a_plus_b(5,7)

print(float(number1))
print(pow(number1,2))
print(str(number1))
#---------------------------------------------------
sum_a_plus_b_print(5,7)

s1=sum_a_plus_b(6,8)
s2=sum_a_plus_b(9,11)
print('s1 =',s1)
print('s2 =',s2)
#----------------------------------------------
# Позиционные аргументы и именованные

# Именнованные аргументы
def hello1(name='Мир'):
    return f'Привет,{name}'
print(hello1())
print(hello1('Вася'))

def pow_custom(number=0):
    return number**2
a=pow_custom()
b=pow_custom(3)
c=pow_custom(number=6)
print(f'a={a}, b={b},c={c}')

# name-позиционный,str1-именнованный,позиционные аргументы всегда идут первыми
def greetings(name,str1='Привет'):
    return f'{str1},{name}'

print(greetings("Иван"))
print(greetings(name='Маша',str1="Как дела"))
#----------------------------------------------
def isEven(x):
    return x%2==0
print(isEven(9)) #False
print(isEven(8)) #True

def isEvenList(lst):
    l1=[]
    for i in lst:
        if i%2==0:
            l1.append(True)
        else:
            l1.append(False)
    return l1
print(isEvenList([1,2,3,4,5]))
tf=isEvenList([1,2,3,4,5])
if False in tf:
    print(f'В списке [1,2,3,4,5] есть нечетные числа')


def isEvenListOne(lst):
    l1=[]
    for i in lst:
        if i%2==0:
            l1.append(True)
        else:
            l1.append(False)
    if False in l1:
        return f'В списке {lst} есть нечетные числа'
    else:
        return f'В списке {lst} все  числа четные'
print(isEvenListOne([2,4,6,8]))