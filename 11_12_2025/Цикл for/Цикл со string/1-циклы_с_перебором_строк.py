#1
word='AbRaCaDaBrA'
#перебор букв в строке
for alphabet in word:
    print(alphabet,end=' ')
print()
print('**'*10)
print('AB'.isupper())
#-------------------------------------
print('****'*9)
string_ipper_lower='sdgfhjjnFGHJKghjk,?:9'
print(len(string_ipper_lower))

count_upper=0
count_lower=0
count_numbers=0
count_simbols=0
for alph in string_ipper_lower:
    if alph.isupper():
        count_upper += 1
        print(f"{alph}:{count_upper}")
    elif alph.islower():
        count_lower += 1
        print(f"{alph}:{count_lower}")
    elif alph.isdigit():
        count_numbers += 1
        print(f"{alph}:{count_numbers}")
    else:
        count_simbols += 1
        print(f"{alph}:{count_simbols}")
print(f"Кол-во букв в верхнем регистре: {count_upper}")
print(f"Кол-во букв в нижнем регистре: {count_lower}")
print(f"Кол-во цифр: {count_numbers}")
print(f"Кол-во спецсимволов: {count_simbols}")