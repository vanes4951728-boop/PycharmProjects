# Пользователь вводит два числа , нужно отдельно посчитать сумму четных чисел , нечетных чисел
# кратных 9 в указанном диапазоне, + среднее арифмитическое каждой группы

number1=int(input('Введите первое число='))
number2=int(input("Введите второе число="))
summ_even=0
summ_odd=0
summ_9=0

count_even=0
count_odd=0
count_9=0

while number1<=number2:
    if number1%2==0:
        summ_even+=number1
        count_even+=1
    else:
        summ_odd+=number1
        count_odd+=1
    if number1%9==0:
        summ_9+=number1
        count_9+=1
    number1+=1
print(f'Сумма четных={summ_even},среднее арифмитеческое={summ_even/count_even}')
print(f'Сумма нечетных={summ_odd}, среднее арифметическое={summ_odd/count_odd}')
print(f'Сумма кратных 9={summ_9}, среднее арифметическое={summ_9/count_9}')