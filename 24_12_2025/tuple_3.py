# кортеж
tuple_1=(1,2,3,4,5)
print(tuple_1)
l1=list(tuple_1)
print(l1)
#---------------------------
fruits=['apple','grape','watermelon','banana','melon']
tf=tuple(fruits)
print(tf)
#----------------------------------
lf=[fruit for fruit in tf if len(fruit)<6]
print(lf)
print(tuple(lf))
#------------------------------------------
tuple_2=tuple([(i+5)**2 for i in tuple_1])
print(tuple_2)
