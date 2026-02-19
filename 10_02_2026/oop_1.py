# 1
# __dir__

class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def __dir__(self):
        return ['name','age','hello']

    def hello(self):
        return f'Hello, student name is {self.name}--{self.age} years old'
p=Person('Julia',23)
print(dir(p))

class Car:
    def __init__(self,make,model):
        self.make=make
        self.model=model

    def __dir__(self):
        default=super().__dir__()
        custom=['make','model','car_info']
        return sorted(set(default+custom))

    def car_info(self):
        return (f'Марка: {self.make}\n'
                f'Модель: {self.model} ')

c1=Car('Volkswagen','Tuareg')
print(dir(c1))
from pprint import pprint
pprint(dir(c1))

class Config:
    def __init__(self):
        self.__settings={
            'debug':False,
            'log_level':'INFO',
            'timeout':30
        }

    def __dir__(self):
        base=super().__dir__()
        settings=[f'get_{k}' for k in self.__settings]
        settings+=[f'set_{k}' for k in self.__settings]
        return sorted(set(base+settings))

    def __getattr__(self, item):
        if item.startswith('get_'):
            key=item[4:]
            return lambda : self.__settings.get(key)
        elif item.startswith('set_'):
            key=item[4:]
            return lambda v: self.__settings.update({key:v})
        raise AttributeError(item)
c1=Config()
print(dir(c1))
settings1={'debug':False,
           'log_level':"INFO",
           "timeout":30}

settings=[f'get_{k}' for k in settings1]
# print(settings)
settings+=[f'set_{k}' for k in settings1]
print(settings)

for i in settings:
    if i.startswith('get_'):
        print(i[4:])
        print(settings1.get(i[4:]))