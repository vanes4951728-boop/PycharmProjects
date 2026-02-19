print("Start...")
print(__name__)

l1=[0,1,2,3,4,5,6,7,8,9]
def func(l):
    l1=[i**2 for i in l if i%2==0]
    return l1

if __name__=='__main__':
    print('Start func([1,0,3,4,6])')
    ln=[1,0,3,4,6]
    lnew=func(ln)
    print(lnew)
else:
    print('Необходим запуск из главного файла',__name__)