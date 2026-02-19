import math

def multiply_range(start,end):
    if start>end:
        start,end=end,start
    return math.prod(range(start,end+1))

num1=int(input("Введите число 1: "))
num2=int(input("Введите число 2: "))

result=multiply_range(num1,num2)

print(result)