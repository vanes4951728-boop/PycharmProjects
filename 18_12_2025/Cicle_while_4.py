# Выыод элементов строк
# str_input=input()
# i=0
# while i<len(str_input):
#     print(str_input[i])
#     i+=1
#--------------------------------

# вывод элементов строки, пока не найдет элемент со значением ",", затем выйдет из цикла
# str_2=input()
# i=0
# while i<len(str_2):
#     if str_2[i]==',':
#         break
#     print(str_2[i])
#     i+=1
# print('END')

#----------------------

# вывод середины строки
# print('hello'[1])
# print('hello'[5]) #Error
str_3=input()
i=0
while i<len(str_3):
    print(str_3[i], end='')
    if i==len(str_3)/2 or (i+1)==int(len(str_3)/2):
        i+=1
        break
    i+=1