# пустой список
# l=[]
# -------------------------------
# методы списков
# append добавляет элемент в конец списка;
# copy возвращает копию списка;
# del удаляет элемент(ы) из списка;
# clear удаляет все элементы из списка;
# count(x) возвращает число элементов, равных х в списке;
# extend(x) добавляет список х в конец списка;
# index(x) возвращает номер первого вхождения х в список; можно указать с какого
# по какой номер в списке искать х (как в find у строк);
# insert(i, x) вставляет в список на место i элемент x ;
# min возвращает минимальный элемент списка;
# max возвращает максимальный элемент списка;
# pop возвращает элемент списка и удаляет его из списка;
# remove(x) удаляет первое вхождение элемента x из списка;
# reverse разврачивает список в обратном порядке следования элементов;
# sort сортирует список;
# join() превращает список в строку (элементы должны быть типа str )

# -----------------------------------------------
# l=[]
# l.append()
# l.copy()
# l.clear()
# l.count()
# l.extend()
# l.index()
# l.insert()
# min(l)
# max(l)
# l.pop()
# l.remove()
# l.reverse()
# l.sort()
# ''.join(l)

# ------------------
# l.append()
l_new=['OLga',"Max","Ivan","Boris","Elizabeth"]
l_new.append('Galina')
print(l_new)

# ---------
# l.index()
l_new_1=['OLga',"Max","Ivan","Boris","Elizabeth"]
print(l_new_1.index('Boris'))
l_numbers=[1,1,1,3,5,1]
print(l_numbers.index(1))
# -------------------

# l.extend()
n1=[1,2,3,4,5]
l_new_2=['OLga',"Max","Ivan","Boris","Elizabeth"]
# n1.append(l_new_2)
n1.extend(l_new_2)
print(n1)
# ----------------
# l.insert()
n2=[1,2,3,4,5]
l_new_3=['OLga',"Max","Ivan","Boris","Elizabeth"]
l_new_3.extend(n2)
print(l_new_3)

l_new_3.insert(5,'Julia')
print(l_new_3)

# --------------------
l_numbers_2=[1,1,1,3,5,1,5]
print(l_numbers_2.index(1,3,6))
print(l_numbers_2.count(1))
for i in range(len(l_numbers_2)):
    if l_numbers_2[i]==1:
        print(f'index_{i}={l_numbers_2[i]}')
# --------------------------------------
# l.remove()
l4=[1,1,1,3,5,1,5]
l4.remove(1)
print(l4)
# -----------
# l.copy()
# la=[1,2,3,4,5]
# lb=la
# lb.remove(1)
# print(lb)
# print(la)
la=[1,2,3,4,5]
lb=la.copy()
lb.remove(1)
print(lb)
print(la)
# ------------------
# l.clear()
print(la)
print(lb)
lb.clear()
print(lb)
print(la)
# ------------------------------
# 4-способа перевернуть список
l_0=[1,2,3,4,5,6,7,8,9]
l_n=l_0.copy()
# 1.
# l.reverse()
l_n.reverse()
print(l_0)
print('1-й способ: ',l_n)
# 2
print("2-й способ",l_0[::-1])
# 3
# reversed()
rev_list1=list(reversed(l_0))
print("3-й способ",rev_list1)
# 4
l5=[1,2,3,4,5,6,7,8,9]
l5_rev=[]

for i in range(len(l5)-1,-1,-1):
    # print(i)
    l5_rev.append(l5[i])
print('4-й способ',l5_rev)
# --------------------------
for i in range(0,9):
    print(i, end=' ')
print()
for i in range(8,-1,-1):
    print(i,end=' ')
print()
# ----------------
# l.count()
l6=[1,1,3,4,5,1]
print(l6.count(1))
# --------------
# l.pop()
ln7=['Olga',"Max","Ivan","Boris","Elizabeth"]
name=ln7.pop(3)
print(name)
print(ln7)
# -----------------
# max(l)
l_max=[1,2,3,4,5,6,7,8,9,10]
print(max(l_max))

# min(l)
l_min=[1,2,3,4,5,6,7,8,9,10]
print(min(l_min))
# ------------
# l.sort()
list_sort=[1,47,42,13,9,6,21,100,12]
list_sort.sort()
print(list_sort)
list_sort.sort(reverse=True)
print(list_sort)