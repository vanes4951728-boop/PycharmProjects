# 1
# collections.Counter - вид словаря, который позволяет подсчитывать количество
# вхождений или наиболее (наименее) часто встречающихся элементов. Принимает
# итерируемый аргумент и возвращает словарь, в котором ключами служат
# индивидуальные элементы, а значениями – количества повторений элемента в
# переданной последовательности.
# 2
# collections.Counter.elements()-  возвращает список элементов в лексикографическом порядке;
# 3
# collections.Counter.most_common([n])-возвращает n наиболее часто встречающихся элементов, в
# порядке убывания встречаемости. Если n не указано, возвращаются все элементы;
# 4
# collections.Counter.subtract([iterable-or-mapping]) – вычитание;
# 5
# collections.defaultdict-  ничем не отличается от обычного словаря за исключением того, что
# по умолчанию всегда вызывается функция, возвращающая значение;
# 6
# collections.OrderedDict - ещё один похожий на словарь объект, помнит порядок,
# в котором ему были даны ключи
# 7
# collections.OrderedDict.popitem(last=True) - удаляет последний элемент если last=True , и первый, если
# last=False ;
# 8
# collections.OrderedDict.move_to_end('key',last=True) - добавляет ключ в конец если last=True , и в
# начало, если last=False ;
# другие методы в collections-https://docs.python.org/3/library/collections.html
# -----------------
# Задача.
# Подсчитать сколько раз встречается каждая буква в слове "abracadabra"
string_1='abracadabra'
print(string_1.count('a'))
# for i in string_1:
#     print(string_1.count(i))
import collections
count_elements=collections.Counter(list(string_1))
print(count_elements)
print(dict(count_elements))

print(f'Все элементы в списке из кортежей : {count_elements.most_common()}')
print(f'3  наиболее встречающиеся элементы: {count_elements.most_common(3)}')
print(f'наименее встречающиеся элементы: {count_elements.most_common()[:-3:-1]}')