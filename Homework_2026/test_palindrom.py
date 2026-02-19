from Palindrom import is_palindrom

def test_palindrom():
    test_ceses=[
        "А кто такие фиксики",
        "Левел",
        "Python",
        "12321",
        "Привет",
        "Madam",
        "Was it a car or a cat I saw"
    ]

    for case in test_ceses:
        result=is_palindrom(case)
        print(f'Проверка строки {case} {result}')

if __name__=="__main__":
    test_palindrom()