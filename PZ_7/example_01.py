import random


try:
    n = int(input("Размер: "))
    if n <= 0:
        raise ValueError
    chars = [chr(random.randint(45, 100)) for _ in range(n)]
    text = "".join(chars)
    # isalpha проверяет принадлежность символа к буквам.
    print("Исходная строка:", text)
    print("Количество букв:", sum(c.isalpha() for c in chars))
    print("Результирующая строка:", text.lower())
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
