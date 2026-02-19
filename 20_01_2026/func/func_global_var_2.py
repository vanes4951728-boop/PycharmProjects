fname,lname='Ivan','Ivanov'
#1
def local_var():
    fname='Сергей'
    print(fname,lname)
local_var()
print(fname,lname)

#2
auto="ВАЗ"
def change_0():
    auto_0=auto
    auto_0+='  новый'
    print(auto_0)

def change_auto_brand(new_brand):
    global auto
    auto=new_brand

def change_2():
    auto='Volga'

change_0()
print(auto)
print(auto)
change_auto_brand('КАМАЗ')
print(auto)
change_2()
print(auto)