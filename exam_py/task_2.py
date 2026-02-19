def is_prime(number):
    """Проверяет, является ли число простым"""
    if number <= 1:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    for i in range(3, int(number ** 0.5) + 1, 2):
        if number % i == 0:
            return False
    return True

def find_primes_in_range():
    try:
        start = int(input("Введите начало диапазона: "))
        end = int(input("Введите конец диапазона: "))
        if start > end:
            print("Ошибка: начало диапазона должно быть меньше конца")
            return

        print(f"\nПростые числа в диапазоне от {start} до {end}:")
        for num in range(start, end + 1):
            if is_prime(num):
                print(num, end=' ')

    except ValueError:
        print("Ошибка: введите целые числа")

if __name__ == "__main__":
    find_primes_in_range()

# Вводим следующие значения: Начало диапазона 10 , конец диапазона 50