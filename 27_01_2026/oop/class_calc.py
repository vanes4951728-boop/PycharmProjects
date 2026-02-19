number=10
print(type(number))
class Calculator:
    def a_minus_b(self,a,b):
        return a-b
    def a_division_b(self,a,b):
        try:
            return a/b
        except ZeroDivisionError as ze:
           return ze
    def a_multiply_b(self,a,b):
        return a*b

    def a_plus_b(self,a,b):
        return a+b
calc=Calculator()
print(calc.a_minus_b(5,7))
str1='abcd'
print(str1.count('a'))
class Calculator1:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def a_minus_b(self):
        return self.a-self.b
    def a_division_b(self):
        try:
            return self.a/self.b
        except ZeroDivisionError as ze:
           return ze
    def a_multiply_b(self):
        return self.a*self.b

    def a_plus_b(self):
        return self.a+self.b

calc1=Calculator1(5,7)
print(calc1.a_minus_b())

