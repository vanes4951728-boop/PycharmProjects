a=5
b="7"
print(a+int(b)) #арифметическая операция
print(str(a)+b) #сложение строк(конкатенация)

# ------------
age=25
print("Hello, Ivan. Your age is "+str(age))

current_year=2025
year_of_bearth=1997

age=current_year-year_of_bearth
print("Your age "+str(age)+"!")

# форматированная строка
print(f"Ваш возраст => {age} ")

# ----------------------------------
number1=1
number2=3.6
print(int(number2))
print(float(number1))

n3=str(float(number1))
print('Number n3='+n3)
# print(int('hello')) Error

_number="10"
print(int(_number))