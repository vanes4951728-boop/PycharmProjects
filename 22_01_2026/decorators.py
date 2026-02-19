# Декораторы
# def <название декоратора>(функция):
#     def wrapper(): функция обертка(внутри осущетвляем модификацию передаваемой функции)
# действие функции
#     return wrapper()
def upper_str(func):
    def wrapper():
        text=func()
        text_upper=text.upper()
        return text_upper
    return wrapper


@upper_str
def say_hi():
    return 'Привет всем!'

print(say_hi())
# ----------------------------------------
import random,string

def pow_elem(func):
    def wrapper(n):
        password=func(n)
        passw=[]
        for i in list(password):
            if i.isdigit():
                i=str(int(i)*2)
                passw.append(i)
            return ''.join(passw)
        return wrapper

def generate_password(length_pass):
    password_str=string.ascii_letters+string.digits+string.punctuation
    password_list=random.choices(password_str,k=length_pass)
    password="".join(password_list)
    return password
print(generate_password(10))