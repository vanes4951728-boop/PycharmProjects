import platform
import sys

print(sys.path)

print(platform.system())

def summ_a_plus_b(a,b):
    return a+b
if __name__=='__main__':
    print('hello')
    print(summ_a_plus_b(9,11))
    print('file name',__name__)
    print('end')