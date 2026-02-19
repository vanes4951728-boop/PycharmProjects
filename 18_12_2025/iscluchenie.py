# try-код, который может вызвать исключения;
# except-код, который должен выполниться при возникновении исключения;
# else-выполняется когда исключения не было вызвано
# finally-код, который должен выполняться в любом случае
# try:
# except
# else:
# finally:
# print(1/int(input()))

# a=int(input())
# b=int(input())
# print(a/b)
# -----------
# a=int(input())
# b=int(input())
# try:
#     print(a/b)
# # except:
# #     print('Делить на ноль нельзя')
# except ZeroDivisionError:
#     print('Делить на ноль нельзя')

try:
    a=int(input())
    b=int(input())
    print(a/b)
# ValueError-возникает когда в функцию передается объект правильного типа,
# но имеющий некорректное значение
except ValueError:
    print("Невозможно преобразовать строку в число ")
# ZeroDivisionError  возникает при попытке делить на ноль
except ZeroDivisionError:
    print("Делить на ноль нельзя")
# Exception  - неизвестная ошибка
except Exception:
    print("Неизвестная ошибка")
# если except не вызван
else:
    print("операция выполнена")
finally:
    print("Программа завершена")
print("------------------------")
#----------------------------------------------------


try:
    a=2
    b='3'
    print(a+b)
except TypeError:
    print('Нельзя сложить строку в число')
except Exception:
    print("Неизвестная ошибка")
#-----------------------------------------------
print("------------------------")
# IndexError-индекс не существует
try:
    word='Hello'
    print(word[6])
except IndexError:
    print('Элемент по такому индексу не найден')
except Exception:
    print("неизвестная ошибка")
