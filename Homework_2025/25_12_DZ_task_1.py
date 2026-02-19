tuple1=(1,4,3,8,10,2)
tuple2=(13,23,34,6,9)

print("Кортеж 1:", tuple1)
print("Кортеж 2:", tuple2)

combined_tuple=tuple1+tuple2
combined_list=list(combined_tuple)
combined_list.sort()
sorted_tuple=tuple(combined_list)

print("Общий кортеж:",sorted_tuple)