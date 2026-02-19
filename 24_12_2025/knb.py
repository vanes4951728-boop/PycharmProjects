# программа камень ножницы бумага

import random
#
# list1=['бумага',"камень","ножницы"]
# print(random.choice(list1))

# кортеж для выбора компьютера
# igra_vibor=('к',"н","б")
# print(type(igra_vibor))

# выбор игрока
# turn=input('Выберите камень-к ножницы-н бумага-б\n')

# -------------------------------
# комбинации победы игрока/ничьей/компьютера
# к|н б|к н|б     к|к  б|б н|н    к|б  б|н  н|к
# result=turn+computer
# ------------
igra_vibor=('к',"н","б")

comp=0
user=0

while True:
    computer=random.choice(igra_vibor)
    turn=input('Выберите камень-к ножницы-н бумага-б\n')
    if turn !='к' and turn!="б" and turn!='н':
        print('выберите к н б')
    # elif turn=='к' or turn=='н' or turn=='б':
    else:
        result=turn+computer
        if turn==computer:
            print('ничья')
        elif result in ('кн', 'бк','нб'):
            print("вы победили")
            user+=1
        else:
            print("вы проиграли")
            comp+=1
        print("Выбор игрока|компьютера ")
        print("<","-"*10,'>')
        print(turn,computer)
        print("<", "-" * 10, '>')
        # условие для выхода из цикла
        if comp==3 or user==3:
            print('конец игры', user,":",comp)
            if user==3:
                print("Игрок победил")
            if comp== 3:
                    print("Компьютер победил")
            break
