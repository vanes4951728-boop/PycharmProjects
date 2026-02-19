#
# a=5
# print(a)
# b=a
# print(b)
# b=7 #переприсваивем
# print(b)
# ----------------------
a=5
b=7
print(a,b,sep=',')
print(a+b)
w1="5"
w2="7"
print(w1,w2,sep=',')
print(w1+w2)
# ---
# переприсвоение значений переменных друг другу.
a,b=b,a

print(a,b,sep=',')
# ---------
# не следует давать переменным названия ключевых слов
# max=8
# print(max)
print(help('keywords'))

# ---------
number1=15
number2=3
number3=number1/number2
print(number3)

print(type(number1))
print(type(number2))
print(type(number3))

print(int(number3))
print(type(int(number3)))

ns='5'
print(type(ns))
ni=int(ns)
print(type(ni))
print(ni)