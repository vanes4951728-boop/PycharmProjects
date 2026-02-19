# age=input('Введите возраст: ')
#
# if age.isdigit():
#     age=int(age)
#     if age>=18:
#         print("Pass")
#     else:
#         print('Warning!')
# else:
#     print('Возраст прописывается в числовом формате')

    #---------------------------------------------------
# string_number = input('Введите число: ')
# print(type(string_number))
# if string_number.isdigit():
#     print(6 + int(string_number))
# else:
#     print(False)

#-----------------------------------------------------

# isupper()-проверяет, все ли символы в строке находятся в верхнем регистре
words='Операторы ветвлений. Логические операторы. Строки. Методы строк'

# False
print(words.isupper())

word_upper="ОПЕРАТОРЫ"

# True
print(word_upper.isupper())
#-----------------------------------------
# islower()-проверяет, все ли символы в строке находятся в нижнем  регистре

# False
print(words.islower())

word_lower="операторы"

# True
print(word_lower.islower())
#-------------------------------------------
# isspace()-проверяет, состоит ли строка только из пробельных символов
string_space='     '

# \n newline -перенос строки
# \t tab -табуляция

string_space_1='\t     \n'
# True
print(string_space.isspace())
# True
print(string_space_1.isspace())
# False
print(words.isspace())
print('Чек\n\tогурцы')
#---------------------------------------------
# istitle()-проверяет, начинаются ли слова в строке с заглавной буквы
print(words.istitle())
# False
print(words.istitle())

# True
words_title='Операторы Ветвлений. Логические Операторы. Строки. Методы Строк'
print(words_title.istitle())