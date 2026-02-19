#words='Операторы ветвлений. Логические операторы. Строки. Методы строк'
word1='abc'
print(len(word1))
print(len(word1))
list1=['apple',"orange","lemon","watermelon",'melon']
 # Срезы в Python — это механизм, который позволяет выбирать определённую часть последовательности,
# такой как строка, список или кортеж.
# Для того чтобы сделать срез, нужно использовать индексы в строке, списке, кортеже
# элементы строки, списка, кортежа начинаются с 0 индекса, иначе говоря [0][1][2][3][4][5]...

print(list1[0])  #apple
print(list1[4])  #melon
print(list1[-1]) #melon

words='Операторы ветвлений. Логические операторы. Строки. Методы строк'
print(words[0])
print(words[1])
print(words[-1])

# [start_index:end_index+1]
w1=words[0:9]
print(w1)
print(words[8]) #ы

#------------------------------------------------------

print(words.find('р'))
print(words.find('ы'))

print(words.find('С'))
print(words[43:49].find('р'))
print(words[45])

print(list1[0:3])


list2=['apple',"orange","lemon","watermelon",'melon']

print(list2[0:3:2])
print(list2[::2])

# a=.5
print(list2[:3])
print(list2[1:3])
print(list2[::2])
print(list2[1:4])

words1='Операторы ветвлений. Логические операторы. Строки. Методы строк'

print(words1[0:9])
print(words.find('в'))
print(words.find(' '))

print(words1[10:19])
print(words1[:9])
print(words1[:9:2])
print(words1[10:19:2])

print(words1[::2])

print(words1[::-1])
print(list2[::-1])
print(words1[len(word1)-1])
print(list2[len(list2)-1])
print(list2[-1])