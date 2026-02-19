def divide_first(a,b):
    try:
        return a/b
    except ZeroDivisionError as zde:
       return zde
    # else:
    #    pass
    finally:
        print("Завершение выполнения программы")
print(divide_first(9,1))
print(divide_first(9,0))

def divide_two(a,b):
    if b==0:
        raise ZeroDivisionError('На ноль делить нельзя')
    return a/b

# print(divide_two(9,0))
