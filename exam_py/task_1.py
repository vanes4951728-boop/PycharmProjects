def calculate(num1,num2,operator):
    try:
        if operator=='+':
            return num1+num2
        elif operator=='-':
            return num1-num2
        elif operator=='*':
            return num1*num2
        elif operator=='/':
            if num2==0:
                return 'Ошибка: деление на ноль невозможно'
            return num1/num2
        else:
            return 'Ошибка: неверный оператор'
    except Exception as e:
        return f"Произошла ошибка: {str(e)}"

def main():
    try:
        num1=float(input("Введите первое число:"))
        num2=float(input("Введите второе число:"))
        operator=input("Введите оператор (+,-,*,/):")
        result=calculate(num1,num2,operator)
        print(f"Результат: {result}")
    except ValueError:
        print("Ошибка: введите корректные числовые значения")

if __name__=="__main__":
    main()