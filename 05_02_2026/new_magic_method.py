# ___new___ , вызывается непосредственно перед созданием объекта класса
# метод  ___new___  возвращает адрес нового созданного объекта

class Object:
    def __new__(cls,*args,kwargs):
        instance=super().__new__(cls)
        return instance

    def __init__(self,val):
        self.val=val

class Distance(float):
    def __new__(cls, value,unit):
        instance=super().__new__(cls,value)
        instance.unit=unit
        return instance
    # def __init__(self,value,unit):
    #     super().__init__(value)
    #     self.unit=unit

miles=Distance(31.0,'miles')
print(miles)
print(miles.unit)

print(isinstance(miles,float))
print(isinstance(miles,Distance))