p=float(input("Введите процент P: "))
day=1
distance=10.0
total_distance=10.0

if p<=0 or p>=50:
    print("Ошибка: процент должен быть больше 0 и меньше 50")
else:
    while total_distance<=200:
        distance=distance *(1+p/100)
        total_distance+=distance
        day+=1
    print(f"Кол-во дней:{day} Суммарный пробег: {total_distance}")
