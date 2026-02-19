# 1 continue пропуск итерации

# вывести нечетные от 1 до 10
for i in range(1,10):
    if i%2==0:
        continue
    print(i)
print()
# 2 break -прерывание цикла
for i in range(1,16):
    if i==9:
        break
    print(i)