list1=[10,20,30,40,50]
list2=[60,70,80,90,100]
list3=[110,120,130,140,150]

print("Начальные списки:")
print(list1,list2,list3)

combined_list=list1+list2+list3

print("\nОбщий список:")
print(combined_list)

combined_list.reverse()
reversed_list=combined_list

print("\nСписок в обратном порядке:")
print(reversed_list)