from itertools import count

word='Hello World'
for i in word:
    print(i*2)
#-----------------------

word2='Hello World'
# print(word2.count('l'))
count=0
for i in word2:
    if i=='l':
        count+=1
print('Кол-во:',count)
#----------------------------
word_inp=input('Введите строчку: ')
w=input('Введите букву: ')
count=0
for i in word_inp:
    if i==w or i==w.upper():
        count+=1
print('Кол-во:',count)