# глобальная и локальная область видимости
# если работаем с глубокой вложенностью и необходимо менять переменную внутри функции
# из вложенной функции, то использование global не подходит,
# global обращается к переменным вне области функции
#1
# a=30
#
# def foo():
#     a=20
#     def foo_1():
#         global a
#         a=10
#         print(a)
#     print(a)
#     foo_1()
#     print(a)
# print(a)
# foo()
# print(a)


#2
a=30
# 2
def foo():

    a=20
    def foo_1():
        nonlocal a
        a=10
        print(a)
    print(a)
    foo_1()
    print(a)
print(a)
foo()
print(a)