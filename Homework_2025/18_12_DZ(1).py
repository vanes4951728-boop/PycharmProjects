total_sum=0
print("Введите число: ",end='')
number=int(input())
while number !=0:
    total_sum+=number
    print("Следующее число: ",end='')
    number=int(input())
print("s=",total_sum)