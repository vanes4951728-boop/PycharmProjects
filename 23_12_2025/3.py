# Огурец,капуста,лук,лук,арбуз,дыня
# my_list1=input().split(',')
# print(my_list1)
#
# my_list2=my_list1[::2]
#
# print(my_list2)
#------------------------------
# list1=input().split(';')
# print(f'список с элементами типа строка {list1}')
# for i in range(len(list1)):
#     list1[i]=int(list1[i])
# print(f'список с элементами типа целочисленный {list1}')
# #-------------------------------------------------------------
# # объединение двух списков в один
#
# a=[1,2,3,4,5]
# b=[6,7,8,9]
# c=a+b
# print(f'a:{a} +b:{b} = c:{c}')

#----------------------------------------

# 1
# возведение элементов списка в квадрат
lx=[1,2,3,4,5,6,7,8,9]
lp=[]

for i in lx:
    # print(i)
    lp+=[i**2]
    # print(lp)
print(lx)
print(lp)
#-----------------------------------
# l3=[1,2,3]
# l3.append(4)
# print(l3)
#----------------------------------------
#2
# Возведение элементов в списка квадрат
ly=[1,2,3,4,5,6,7,8,9]
lp2=[]

for i in ly:
    i**=2
    lp2.append(i)
print(ly)
print(lp2)
#---------------------------------------
ln=["Olga","Max","Ivan","Boris" ,"Elizabeth"]

# lnx=ln[0:2]
# lnx.append('Julia')
# lny=ln[2:4]
# ln=lnx+lny
# print(ln)

# ln=ln[0:2]+['Julia']+ln[2:4]
# print(ln)

ln2=[]
for name in ln:
    ln2.append(name)
    if name=='Max':
        ln2.append('Julia')
print(ln2)

#-----------------------------------------
