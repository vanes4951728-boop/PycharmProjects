# 1
from random import choice
# list_w=['Ivan','Boris','Mary',"Kate"]
#
# print(choice(list_w))
# Ivan,Boris,Mary,Kate
# ---------------
# list_w=input().split(',')
# games=int(input())
# if len(list_w)==4:
#     count_1=0
#     count_2=0
#     count_3=0
#     count_4=0
#     for i in range(1,games+1):
#         turn=choice(list_w)
#         if turn==list_w[0]:
#             count_1+=1
#         elif turn==list_w[1]:
#             count_2+=1
#         elif turn == list_w[2]:
#             count_3 += 1
#         else:
#             count_4+=1
#     list_count=[count_1,count_2,count_3,count_4]
#     zip_values=zip(list_w,list_count)
#     players_dict=dict(zip_values)
# print(players_dict)

# лямбда функция
# анонимная функция, не имеет имени, определяется при помощи ключевого слова lambda
# lambda arguments: expression

# winner=max(players_dict,key=lambda x:players_dict[x])
# print(winner)

# ---------------
# 2
# Ivan,Boris,Mary,Kate,Igor,Jenny,Brandon
from collections import Counter
list_w=input().split(',')
games=int(input())
choice_list=[]
for i in range(1,games+1):
    turn=choice(list_w)
    choice_list.append(turn)
count_choice_counter=Counter(choice_list)
count_choice=dict(count_choice_counter)
print(count_choice)

# 1
# winner=max(count_choice,key=lambda x:count_choice[x])
# print(winner)
# 2
winner=[k for k,v  in count_choice.items() if v==max(count_choice.values())]
message=f'Счет: {count_choice}\n{'*******'*10}\nПобедитель(и)->{' и '.join(winner)}'
print(message)