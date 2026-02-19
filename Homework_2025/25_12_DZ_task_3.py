set1={'кошка','собака','попугай'}
set2={'канарейка','хомяк'}

print("Первое множество:",set1)
print("Второе множество:",set2)

combined_set=set1|set2

print("Общее множество:",combined_set)

combined_set.remove('хомяк')

print("Множество после удаления хомяка",combined_set)