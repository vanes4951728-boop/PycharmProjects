set_new_1={1,2,3,4}
set_new_2={3,4,5,6}
#-------------------------
set_new_3=set_new_1.intersection(set_new_2)
print(set_new_3)

set_new_4=set_new_1.difference(set_new_2)
set_new_5=set_new_2.difference(set_new_1)
print(set_new_4)
print(set_new_5)

#-----------------------------------------

set_4_2=set_new_1-set_new_2
set_5_2=set_new_2-set_new_1
print(set_4_2)
print(set_5_2)

#-------------------------------------------------
set_n_1={1,2,3,4}
set_n_2={3,4,5,6}
set_n_3=set_n_1.symmetric_difference(set_n_2)
print(set_n_3)
# 2 способ
set_n_4=set_n_1^set_n_2
print(set_n_4)

