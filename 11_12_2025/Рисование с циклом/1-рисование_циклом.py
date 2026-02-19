#1
#Вывод крестика
for i in range(1,10):
    if i==5:
        print('-'*10)
    else:
        print('\t|')

#2
# Метод center принимает 2 аргумента widht - длина строки с заполненными символами;
# fillchar (необязательный)-символ заполнения

print('i'.center(19))
for i in range(10):
    print(('*'*(i*2+1)).center(19))

# 3
for i in range(12):
    if i==0:
        print('+'.center(40))
    else:
        print(('+'+(' '*(i*2+1))+"+").center(40))

# 4
for i in range(0,12):
    if i==0:
        print(('/'+'\\').center(40))
    else:
        print(('/'+(' '*(i*2))+'\\').center(40))

# 5
for i in range(0,16):
    if i in range(0,5):
        if i==0:
            print(('*'+'/'+'\\'+'*').center(40))
        else:
            print(('*'+'/'+(' '*(i*2))+'\\'+'*').center(40))

    elif i in range(5,10):
        print(('*'+'/' + (' ' * (i * 2-4)) + '\\'+'*').center(40))

    elif i in range(10,16):
        print(('*'+'/' + (' ' * (i * 2-8)) + '\\'+'*').center(40))