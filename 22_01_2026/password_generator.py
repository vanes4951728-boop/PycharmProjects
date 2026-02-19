import random
import string

password='Xrf;jiEk$V'

def generate_password(length_pass):
    password_str=string.ascii_letters+string.digits+string.punctuation
    password_list=random.choices(password_str,k=length_pass)
    global password
    password="".join(password_list)
    return password

print(password)
new_password=generate_password(10)
print(f'Your Password: {new_password}')
print(password)

if __name__=='__main__':
    print(generate_password(7))