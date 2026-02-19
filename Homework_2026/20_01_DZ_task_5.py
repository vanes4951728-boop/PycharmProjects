def count_digits(number):
    number_str=str(abs(number))
    digit_count=len(number_str)
    return digit_count

number=123456789

digits=count_digits(number)

print(f"Количество цифр в числе {number}= {digits}")