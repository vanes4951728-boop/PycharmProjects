#1
for i in range(7):
    print(f'Значение i в данный момент времени ->{i}')
print('*'*10)
#2
for i in range(2,10,2):
    print(f'Значение i в данный момент времени ->{i}')

#3
for i in range(6):
    if i==3:
        continue
    print(i)