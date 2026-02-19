print('My name is',"Ivan, ",end='')
print("QA523")
word1="hello"
# for i in word1:
#     print(i,end=' ')
#     print()
#     print(";")

print('Q',"W","E","R","T","Y",sep='-')

print("Hello, my name is","Ivan",sep=":",end="->")
print("QA523")
print()
print('-'*25)

# Переменная это ярлык, который указывает на объект
# У объектов есть тип(строковый, целочисленный и тд), id(ссылка на оперативную память)
word="QA523"
print(word)
id(word)
print(id(word))
idWord=id(word)
print(idWord)

print(id(10))
print('-'*30)
# ------------
# type
print(type(10))
print(type("hello"))
print(type(4.5))
print(type("10"))

print(type((4,5)))
print(type([4,5]))

w='qa'
print(w)
# переменная Word так же ссылается на объект, на который ссылается переменная w
# Переменные имеют одинаковые значения
Word=w
print(Word)
print(id(w))
print(id(Word))
print("-"*15)
print("Переприсвоили переменной w значение 5, теперь она ссылается на другой объект:")
w=5
print(w)
print(Word)
print(id(w))
print(id(Word))