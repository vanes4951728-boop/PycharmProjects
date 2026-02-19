words='Операторы ветвлений. Логические операторы. Строки. Методы строк'

word_new="Операторы10"
word_alfabet="Строки"

# isalnum-если все символы в строке буквенно-цифровые, возвращает True
print(words.isalnum())

print(word_new.isalnum())
# ----
# isalpha()--проверка, что строка состоит только из букв
print(words.isalpha())
print(word_new.isalpha())
print(word_alfabet.isalpha())

# ------------------------
# isdigit
number="10ю"
# print(int(number)) #Error
number_str="10"
print(number_str.isdigit())

if number_str.isdigit():
    n=int(number_str)
    summ=n+10
    print(summ)