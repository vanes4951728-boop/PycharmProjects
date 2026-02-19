words='Операторы ветвлений. Логические операторы. Строки. Методы строк'

word=words[10:19]
print(word)
# str.capitalize() переводит первый символ строки str # в верхний регистр
print(word.capitalize())

#  str.upper() преобразует все буквенные символы строки
# str в верхний регистр
print(word.upper())

word_upper=word.upper()
print(word_upper)

#  str.lower() переводит все буквенные символы ориги-
# нальной строки str в нижний регистр
print(word_upper.lower())

#  str.title() преобразует первые буквы каждого слова в
# строке str в верхний регистр (а остальные буквы слов
# переводит в нижний регистр)
print(words.title())

#  str.swapcase() преобразует буквенные символы строки
# str, меняя их регистр на противоположный
print(words.swapcase())

# str.count — определяет количество вхождений
print(words.count('р'))

print(words.count('p')) #на англ p

print(words.count('р',0,9))


# str.startswith()-возвращает True, если строка начинается с указанного элемента
print(words.startswith("О"))
print(words.startswith("о"))
# str.endswith()- то же самое но только с конца строки

print(words.endswith('к'))

print(words.startswith('е',2))
print(words.endswith("е",2,12))