def print_even_numbers(number1,number2):
    even_numbers=[]
    print("number1=",number1,"number2=",number2)
    if number1<number2:
        for num in range(number1,number2+1):
            if num%2==0:
                even_numbers.append(num)
    else:
        for num in range(number2,number1+1):
            if num %2==0:
                even_numbers.append(num)
    print("Список чётных")
    print(even_numbers)

print_even_numbers(2,13)