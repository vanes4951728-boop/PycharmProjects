a=[1,2,3]
b=[*a,4,5,6] # * оператор распаковки
print(b)

def print_scores(student,*args):
    print(f'Студент Имя: {student}')
    for arg in args:
        print(arg)
print_scores('Ivan',10,12,11,10,9,11,12)

# **pets(**kwargs)-неагранниченное кол-во пар ключ значение
def print_pet_name(owner,**pets):
    print(f'Владелец Имя: {owner}')
    for pet,name in pets.items():
        if isinstance(name,list):
            print(f'{pet}:{','.join(name)}')
        else:
            print(f'{pet}:{name}')
print_pet_name('Дарья',dog='Шарик',cat='Васька',fish=['Лунтик',"Гарри","Губка Боб"])