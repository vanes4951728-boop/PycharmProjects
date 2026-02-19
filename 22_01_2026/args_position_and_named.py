# 1
# Позиционные аргументы
def print_abc(a,b,c):
    print(a,'is a')
    print(b,'is b')
    print(c,'is c')
print_abc(1,2,4)

print('')
# 2
# Именнованные аргументы
def print_abc_named(a,b,c=None):
    print(a, 'is a')
    print(b, 'is b')
    print(c, 'is c')
print_abc_named(1,2)
print('                        ')
# 3
# именованные аргументы идут после позиционных
# def print_abc_named(a,b=None,c):
#     print(a,'is a')
#     print(b,'is b')
#     print(c,'is c')
# print_abc_named(1,2)
print()
# 4

def print_abc_named_с(a,b,c=5):
    print(a,'is a')
    print(b,'is b')
    print(c,'is c')
print_abc_named_с(1,2)
print()
print_abc_named_с(1,2,6)
print()
# 5
def print_all_abc_named(b=6,c=1,d=4,a=0):
    print(a,'is a')
    print(b,'is b')
    print(c,'is c')
    print(d,'is d')
print_all_abc_named()
print()
print_all_abc_named(9,17,31,13)
print()
print_all_abc_named(a=9, c=31,b=17,d=13)