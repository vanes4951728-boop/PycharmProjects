def is_palindrom(text: str) -> bool:
    """
    Функция проверяет, является ли строка палиндромом.

    Параметры:
    text (str): входная строка для проверки

    Возвращает:
    bool: True, если строка палиндром, False - иначе
    """

    text = text.lower()

    text = text.replace(" ", "")

    return text == text[::-1]