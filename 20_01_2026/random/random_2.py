lst=[55,66,77,88,99]
from random import choice,sample,choices
print(choice(lst))
print(sample(lst,k=3))
percents=[.7,.18,.08,.03,.01]
list_new=choices(lst,weights=percents,k=3)
print(list_new)
#----------------------------------------------
from random import seed,random
#--------------------------------------------
seed(10)
print(random())
seed(10)
print(random())
seed(10)
print(random())
seed(6)
print(random())
seed(6)
print(random())
seed(5)
print(random())
seed(5)
print(random())

seed()
print()
for i in range(5):
    seed(7)
    print(random())