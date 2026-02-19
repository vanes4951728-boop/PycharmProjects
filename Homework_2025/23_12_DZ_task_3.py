from itertools import count

words=['abracadabra','enikebenike','simsalabim','nonsense']

print("Список", words)

count_e=0
for word in words:
    count_e+=word.count('e')

print("Буква 'e' повторяется", count_e, "раз.")