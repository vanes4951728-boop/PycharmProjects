def FirstLastName(name,lastname):
    name+=(' '+lastname)
    return name
fname,lname='Ivan','Ivanov'
fl_name=FirstLastName(fname,lname)
print(fl_name)

def read (word):
    string_word=f'Какой-то текст со словом:{word}'
    print(string_word)
read("Кот")
read("Сова")

#Области видимости-локальная
def local_var():
    fname='Сергей'
    print(fname,lname)
local_var()
print(lname,lname)