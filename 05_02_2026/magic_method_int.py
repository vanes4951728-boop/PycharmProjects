# class Data:
#     def __int__(self):
#         return 6
#
# x=Data()
# result=int(x)
# print(result)

class Distance:
    def __init__(self,meters):
        self.meters=meters

    def __int__(self):
        return int(self.meters)

dist=Distance('6')
print(int(dist))


class RGB:
    def __init__(self,r,g,b):
        self.r=r
        self.g=g
        self.b=b
    def __int__(self):
        return (self.r<<16)|(self.g<<8)|self.b

color=RGB(255,120,1)
print(int(color))