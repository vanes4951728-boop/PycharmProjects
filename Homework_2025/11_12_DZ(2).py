start = int(input("Введите начало интервала: "))
end = int(input("Введите конец интервала: "))

if start <= end:

    print("Четное->", end='')
    for num in range(start, end + 1):
        if num % 2 == 0:
            print(f"{num} Четное->", end='')
    print()


    print("Нечетное->", end='')
    for num in range(start, end + 1):
        if num % 2 != 0:
            print(f"{num} Нечетное->", end='')
else:
    print("Ошибка: начало должно быть меньше конца!")
