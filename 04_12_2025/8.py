# or и  and -логичекие операторы

x=int(input('Введите число-'))
x**=2
# if
if x==9:
    print(9)
elif x==16 or x==49:
    print('Получилось 16.', "А может 49")
# elif x==16 | x==49:
#     print('Получилось 16.', "А может 49")
elif x==25:
    print("Опять 25")
else:
    print('что-то получилось')
# if elif elif else корректное название-->if elif else

# match
print('<'*3+"-"*15+">"*3)
match x:
    case 1:
        print(True)
    case 81:
        print('получилось 81')
    case 256:
        print(256)
    case 0:
        print(False)
    case 9|16:
        print('9 или 16')
    case _:
        print('ЧТО-ТО!')