# try:
# #     index=int(input('Введите индекс: '))
# #     word='Hello'
# #     print(word[index])
# # except IndexError:
# #     print('Элемент по такому индексу не найден')
# # except ValueError:
# #     print("Невозможно преобразовать строку в число")
# # except Exception:
# #     print("Неизвестная ошибка")
#----------------------------------------------------------

dollar_course=79.95
# rouble_course=.013

while True:
    print('1-конвертировать из долларов в рубли ')
    print("2-конвертировать из рублей в доллары")
    print("0-выйти из программы")
    try:
        command=int(input('Введите номер команды: '))
        if command==1 or command==2 or command==0:
            if command==1:
                while True:
                    try:
                        print('Введите 0-для возврата в меню')
                        summ=int(input('Ввести денежную сумму'))
                        if summ==0:
                            print('Возврат в меню')
                            break
                        else:
                            conv_summ=summ*dollar_course
                            print(f'Сумма в рублях: {conv_summ}')
                    except ValueError:
                        print('необходимо ввести число')
            elif command==2:
                while True:
                    try:
                        print('Введите 0-для возврата в меню')
                        summ = int(input('Ввести денежную сумму'))
                        if summ == 0:
                            print('Возврат в меню')
                            break
                        else:
                            conv_summ = summ /dollar_course
                            print(f'Сумма в рублях: {conv_summ}')
                    except ValueError:
                        print('необходимо ввести число')
                    except ZeroDivisionError:
                        print('ошибка! на ноль делить нельзя')
            else:
                print("Выходим из программы")
                break
        else:
            print("Выберите команды из списка")
    except ValueError:
        print("Необходимо  ввести число")