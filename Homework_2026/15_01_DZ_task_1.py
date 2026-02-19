x = float(input("Введите число: "))

integer_part = int(x)
fractional_part = x - integer_part

import math
rounded_up = math.ceil(x)

print("Дробная часть и целая:", (fractional_part, float(integer_part)))
print("Округление вверх:", rounded_up)
